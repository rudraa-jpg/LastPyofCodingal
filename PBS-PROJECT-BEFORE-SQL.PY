# Part 1
from unittest import result


a = 16

print("PART 1 - The n&(n-1) trick")
print("a =", a,"->",bin(a))
print("a - 1 =", a - 1,"->",bin(a - 1))
print("a & (a - 1) =", a & (a - 1),"->",bin(a & (a - 1)))
print("================================================")
print("====This trick removes the rightmost set bit====")

# Part 2

def po2(num):
    return num > 0 and (num & (num - 1)) == 0

nums = [1, 2, 4, 6, 8, 12, 16, 18, 32]
print("PART 2 - POWER OF 2 CHECK")
for num in nums:
    print(num,"->",bin(num),"->",po2(num))

# Part 3

def po4(num):
    if not po2(num):
        return False

    pos = 0

    while num > 1:
        num = num >> 1
        pos = pos + 1

    return pos % 2 == 0
print("PART 3 - POWER OF 4 CHECK")
for num in nums:
    print(num,"->",po4(num))

# Part 4

def po8(num):
    if not po2(num):
        return False
    pos = 0

    while num > 1:
        num = num >> 1
        pos = pos + 1
    return pos % 3 == 0
print("PART 4 - POWER OF 8 CHECK")
for num in nums:
    print(num,"->",po8(num))

# Part 5

def binary_power(base, exponent):
    ans = 1
    while exponent > 0:
        if exponent & 1:
            ans = ans * base
        base = base * base
        exponent = exponent >> 1
    return ans
print("PART 5 - BINARY EXPONENTIATION")
print("2^5 =", binary_power(2, 5))