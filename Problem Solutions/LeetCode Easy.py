# Question 1:
import string

num = 86

while num >= 10:
    num = sum([int(d) for d in str(num)])
    print(num)

print(f"Process finished, with num = {num}")





