
# ============================================================
# 1. IMPORTS AND CONFIGURATION
# ============================================================

import math
import time
from pathlib import Path

import numpy as np
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

# Files are found relative to this script, so it works from any folder.
PROJECT_FOLDER = Path(__file__).resolve().parent
DATA_FILE = PROJECT_FOLDER / "Synthetic_VaR_Data.xlsx"

PRICES_SHEET = "Asset Prices"
RETURNS_SHEET = "Daily Returns"
DESCRIPTION_SHEET = "Data Description"

RANDOM_SEED = 42
NUMBER_OF_RETURNS = 750             # daily returns; there is one more price than return
FIRST_PRICE_DATE = "2023-01-02"     # a Monday; later dates are weekdays only

ASSET_NAMES = ["Equity Fund", "Bond Fund", "Commodity Fund"]

# Illustrative daily assumptions for each fund (not calibrated to real data).
STARTING_PRICES = {"Equity Fund": 250.00, "Bond Fund": 100.00, "Commodity Fund": 80.00}
DAILY_MEAN_RETURN = {"Equity Fund": 0.00040, "Bond Fund": 0.00015, "Commodity Fund": 0.00020}
DAILY_VOLATILITY = {"Equity Fund": 0.0120, "Bond Fund": 0.0035, "Commodity Fund": 0.0150}

# How strongly each fund reacts to a shared "market" shock (between -1 and 1).
# The correlation between two funds is the product of their two loadings.
MARKET_LOADING = {"Equity Fund": 0.85, "Bond Fund": -0.30, "Commodity Fund": 0.45}

RETURN_PRICE_TOLERANCE = 1e-10      # allowed floating-point gap when re-checking returns


# ============================================================
# 2. SYNTHETIC RETURN GENERATION
# ============================================================

def generate_daily_returns(seed=RANDOM_SEED, number_of_days=NUMBER_OF_RETURNS):
    """Generate correlated daily returns with a simple one-factor model.

    Each day there is one shared market shock M and one private shock e for
    each fund, all drawn from a standard normal distribution. For fund i:

        shock_i  = loading_i * M + sqrt(1 - loading_i^2) * e_i
        return_i = mean_i + volatility_i * shock_i

    The shock has variance 1, so the return has the chosen mean and volatility.
    Two funds are correlated only through M, with correlation loading_i * loading_j.
    """
    random_generator = np.random.default_rng(seed)
    market_shocks = random_generator.standard_normal(number_of_days)
    private_shocks = random_generator.standard_normal((number_of_days, len(ASSET_NAMES)))

    returns = {}
    for column, asset in enumerate(ASSET_NAMES):
        loading = MARKET_LOADING[asset]
        shock = loading * market_shocks + math.sqrt(1 - loading ** 2) * private_shocks[:, column]
        returns[asset] = DAILY_MEAN_RETURN[asset] + DAILY_VOLATILITY[asset] * shock
    return returns


# ============================================================
# 3. SYNTHETIC PRICE GENERATION
# ============================================================

def build_prices(returns):
    """Turn returns into prices: P_t = P_(t-1) * (1 + R_t), starting from STARTING_PRICES.

    There is one more price than return, because the first price has no return before it.
    """
    prices = {}
    for asset in ASSET_NAMES:
        price_path = [STARTING_PRICES[asset]]
        for daily_return in returns[asset]:
            next_price = price_path[-1] * (1 + daily_return)
            price_path.append(next_price)
        prices[asset] = price_path
    return prices


def build_dates(number_of_prices):
    """Weekday (Monday to Friday) dates, one per price. Public holidays are ignored."""
    return pd.bdate_range(start=FIRST_PRICE_DATE, periods=number_of_prices)


# ============================================================
# 4. EXCEL WORKBOOK CREATION
# ============================================================

HEADER_FONT = Font(bold=True, color="FFFFFF")
HEADER_FILL = PatternFill("solid", fgColor="1F3A68")


def write_header_row(sheet, headers):
    for column, header in enumerate(headers, start=1):
        cell = sheet.cell(row=1, column=column, value=header)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center")
    sheet.freeze_panes = "A2"


def save_workbook(dates, prices, returns, path=DATA_FILE):
    """Write the three worksheets. The first return row is left blank on purpose (see below)."""
    workbook = Workbook()

    # Sheet 1: prices
    price_sheet = workbook.active
    price_sheet.title = PRICES_SHEET
    write_header_row(price_sheet, ["Date"] + ASSET_NAMES)
    for row_number, date in enumerate(dates, start=2):
        price_sheet.cell(row=row_number, column=1, value=date.date()).number_format = "yyyy-mm-dd"
        for column, asset in enumerate(ASSET_NAMES, start=2):
            value = prices[asset][row_number - 2]
            price_sheet.cell(row=row_number, column=column, value=value).number_format = "0.0000"

    # Sheet 2: returns. The first date has no previous price, so its return cells stay empty.
    return_sheet = workbook.create_sheet(RETURNS_SHEET)
    write_header_row(return_sheet, ["Date"] + ASSET_NAMES)
    for row_number, date in enumerate(dates, start=2):
        return_sheet.cell(row=row_number, column=1, value=date.date()).number_format = "yyyy-mm-dd"
        if row_number == 2:
            continue
        for column, asset in enumerate(ASSET_NAMES, start=2):
            value = float(returns[asset][row_number - 3])
            return_sheet.cell(row=row_number, column=column, value=value).number_format = "0.0000%"

    for sheet in (price_sheet, return_sheet):
        sheet.column_dimensions["A"].width = 13
        for column in range(2, len(ASSET_NAMES) + 2):
            sheet.column_dimensions[get_column_letter(column)].width = 17

    # Sheet 3: documentation
    description = workbook.create_sheet(DESCRIPTION_SHEET)
    write_header_row(description, ["Item", "Description"])
    rows = [
        ("Purpose", "Synthetic daily data for a first historical-simulation Value at Risk (VaR) model."),
        ("Synthetic data", "These data are SIMULATED. The funds are fictional and the parameters are illustrative, "
                           "not calibrated to any real market."),
        ("Assets", ", ".join(ASSET_NAMES)),
        ("Number of prices", f"{len(dates)} (one per weekday from {dates[0].date()} to {dates[-1].date()})"),
        ("Number of returns", f"{len(dates) - 1} (the first date has no return; see 'First return row')"),
        ("Dates", "Monday to Friday only; public holidays are ignored."),
        ("Return formula", "Simple daily return: R_t = P_t / P_(t-1) - 1"),
        ("Price formula", "P_t = P_(t-1) x (1 + R_t), starting from the prices below."),
        ("First return row", "Blank on purpose: a return needs the previous day's price, and the first date has "
                             "none in this dataset. It is not filled with zero."),
        ("Return model", "shock_i = loading_i x M + sqrt(1 - loading_i^2) x e_i; R_i = mean_i + volatility_i x shock_i. "
                         "M (shared market shock) and e_i (fund-specific shocks) are independent standard normal draws."),
        ("Implied correlations", "corr(i, j) = loading_i x loading_j"),
        ("Random number generator", f"numpy.random.default_rng(seed={RANDOM_SEED}); draw M (all days) first, then e."),
        ("Random seed", str(RANDOM_SEED)),
    ]
    for asset in ASSET_NAMES:
        rows.append((f"{asset} assumptions",
                     f"starting price {STARTING_PRICES[asset]:.2f}; daily mean {DAILY_MEAN_RETURN[asset]:.5f}; "
                     f"daily volatility {DAILY_VOLATILITY[asset]:.4f}; market loading {MARKET_LOADING[asset]:+.2f}"))
    rows += [
        ("Column 'Date'", "Trading date (yyyy-mm-dd)."),
        ("Price columns", "Price of each fund at the close of the date, in rand per unit."),
        ("Return columns", "Simple return from the previous date's price to this date's price, as a decimal "
                           "(displayed as a percentage)."),
        ("Created by", "01_generate_and_load_data.py"),
    ]
    for row_number, (item, text) in enumerate(rows, start=2):
        description.cell(row=row_number, column=1, value=item).font = Font(bold=True)
        cell = description.cell(row=row_number, column=2, value=text)
        cell.alignment = Alignment(wrap_text=True, vertical="top")
        description.cell(row=row_number, column=1).alignment = Alignment(vertical="top")
    description.column_dimensions["A"].width = 26
    description.column_dimensions["B"].width = 100

    workbook.save(path)


# ============================================================
# 5. DATA LOADING
# ============================================================

def load_workbook_data(path=DATA_FILE):
    """Read the two data sheets back from the saved file into pandas DataFrames."""
    if not path.exists():
        raise FileNotFoundError(f"Could not find {path}.")
    prices = pd.read_excel(path, sheet_name=PRICES_SHEET)
    returns = pd.read_excel(path, sheet_name=RETURNS_SHEET)
    return prices, returns


# ============================================================
# 6. DATA VALIDATION
# ============================================================

def validate_loaded_data(prices, returns):
    """Stop with a clear message if the loaded data break any basic rule."""
    required_columns = ["Date"] + ASSET_NAMES
    for table, name in [(prices, PRICES_SHEET), (returns, RETURNS_SHEET)]:
        for column in required_columns:
            if column not in table.columns:
                raise ValueError(f"Column '{column}' is missing from the '{name}' sheet.")
        dates = pd.to_datetime(table["Date"], errors="coerce")
        if dates.isna().any():
            raise ValueError(f"The '{name}' sheet contains an invalid date.")
        if not dates.is_monotonic_increasing or dates.duplicated().any():
            raise ValueError(f"Dates in the '{name}' sheet are not in strictly increasing order.")

    if not prices["Date"].equals(returns["Date"]):
        raise ValueError("The two sheets do not have the same dates.")

    for asset in ASSET_NAMES:
        price_values = prices[asset]
        if price_values.isna().any():
            raise ValueError(f"{asset}: a price is missing.")
        if not np.isfinite(price_values).all() or (price_values <= 0).any():
            raise ValueError(f"{asset}: prices must be positive, finite numbers.")

        # Only the first return may be missing (no previous price); every other one must be present.
        if not pd.isna(returns[asset].iloc[0]):
            raise ValueError(f"{asset}: the first return should be blank, because there is no earlier price.")
        later_returns = returns[asset].iloc[1:]
        if later_returns.isna().any():
            raise ValueError(f"{asset}: a return is missing after the first date.")
        if not np.isfinite(later_returns).all():
            raise ValueError(f"{asset}: a return is not a finite number.")

        # Each return must equal P_t / P_(t-1) - 1, up to floating-point rounding.
        returns_from_prices = price_values / price_values.shift(1) - 1
        largest_gap = (returns_from_prices.iloc[1:] - later_returns).abs().max()
        if largest_gap > RETURN_PRICE_TOLERANCE:
            raise ValueError(f"{asset}: returns do not match prices (largest gap {largest_gap:.2e}).")

    print("Validation passed: sheets and columns present, dates valid and increasing,")
    print("prices positive and finite, only the first return missing, returns match prices.")


def check_reproducibility():
    """Generating twice with the same seed must give identical returns."""
    first = generate_daily_returns()
    second = generate_daily_returns()
    for asset in ASSET_NAMES:
        if not np.array_equal(first[asset], second[asset]):
            raise RuntimeError("The same seed produced different data.")
    print(f"Reproducibility check passed: seed {RANDOM_SEED} gives identical data every time.")


# ============================================================
# 7. BASIC DESCRIPTIVE STATISTICS
# ============================================================

def print_descriptive_statistics(prices, returns):
    daily_returns = returns.iloc[1:]             # drop the blank first row
    print(f"\nDates: {prices['Date'].iloc[0].date()} to {prices['Date'].iloc[-1].date()}")
    print(f"Prices: {len(prices)} rows    Returns used: {len(daily_returns)} rows (first date has no return)")

    print("\nDaily return statistics")
    print(f"{'Asset':<16}{'Mean':>10}{'Std dev':>10}{'Lowest':>10}{'Highest':>10}{'Down days':>11}")
    for asset in ASSET_NAMES:
        values = daily_returns[asset]
        share_down = (values < 0).mean()
        print(f"{asset:<16}{values.mean():>10.4%}{values.std():>10.4%}{values.min():>10.2%}"
              f"{values.max():>10.2%}{share_down:>11.1%}")

    print("\nCorrelation of daily returns (sample)")
    correlations = daily_returns[ASSET_NAMES].corr()
    print(correlations.round(3).to_string())

    print("\nFirst and last prices")
    for asset in ASSET_NAMES:
        print(f"  {asset:<16}{prices[asset].iloc[0]:>10.2f}  ->  {prices[asset].iloc[-1]:>10.2f}")


# ============================================================
# 8. EXECUTION TIME  (measured in main below)
# 9. MAIN EXECUTION BLOCK
# ============================================================

def main():
    start_time = time.perf_counter()

    returns = generate_daily_returns()
    prices = build_prices(returns)
    dates = build_dates(NUMBER_OF_RETURNS + 1)
    save_workbook(dates, prices, returns)
    print(f"Saved {DATA_FILE.name} ({NUMBER_OF_RETURNS + 1} dates, {len(ASSET_NAMES)} assets).")

    # Load the file we just saved, so the checks test the workbook itself.
    loaded_prices, loaded_returns = load_workbook_data()
    validate_loaded_data(loaded_prices, loaded_returns)
    check_reproducibility()
    print_descriptive_statistics(loaded_prices, loaded_returns)

    elapsed = time.perf_counter() - start_time
    print(f"\nScript 1 execution time on this machine: {elapsed:.3f} seconds")


if __name__ == "__main__":
    main()
