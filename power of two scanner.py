n = 16
print("part 1 :the n&(n-1)trick")
print("n =", n, "->", bin(n))
print("n-1=", n - 1, "->", bin(n - 1))
print("n&(n-1)=", n & (n - 1), "->", bin(n & (n - 1)))

print("this trick removes the rightmost set bit.")


def is_power_of_2(num):
    return num > 0 and (num & (num - 1)) == 0


def is_power_of_4(num):
    if not is_power_of_2(num):
        return False

    position = 0
    while num > 1:
        num = num >> 1
        position = position + 1

    return position % 2 == 0


def is_power_of_8(num):
    if not is_power_of_2(num):
        return False

    position = 0
    while num > 1:
        num = num >> 1
        position = position + 1

    return position % 3 == 0


def binary_power(base, exponent):
    answer = 1

    while exponent > 0:
        if exponent & 1:
            answer = answer * base

        base = base * base
        exponent = exponent >> 1

    return answer


numbers = [1, 2, 4, 6, 8, 12, 16, 18, 32]

print("part 2 :power of 2 check")
for num in numbers:
    print(num, "->", bin(num), "->", is_power_of_2(num))

print("part 3 power of 4 check")
for num in numbers:
    print(num, "->", is_power_of_4(num))

print("part 4:power of 8 check")
for num in numbers:
    print(num, "->", is_power_of_8(num))

print("PART 5 bunary exponential")
print("2^5 =", binary_power(2, 5))
print("3^4 =", binary_power(3, 4))
print("5^3 =", binary_power(5, 3))

print("SUMMARY")
print("power of 2: only one bit is set.")
print("power of 4: set-bit position is even.")
print("power of 8: set-bit position is divisible by 3.")
print("Binary exponentiation🟰calculates powers quickly.")
