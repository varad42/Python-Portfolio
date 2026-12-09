def fizzbuzz(n):
    for i in range(1, n+1):
        if i%3 == 0 and i%5 == 0:
            print("fizzbuzz")
        elif i%3 == 0:
            print("fizz")
        elif i%5 == 0:
            print("buzz")
        else:
            print(i)
fizzbuzz(15)
# 1, 2, Fizz, 4, Buzz, Fizz, 7, 8, Fizz, Buzz, 11, Fizz, 13, 14, FizzBuzz



def power(base, exponent):
    answer = 1                      # empty accumulator
    while exponent != 0:
        answer = answer * base
        exponent = exponent - 1
    return answer

print(power(2, 5))  # 32
print(power(3, 3))  # 27
print(power(10, 0))  # 1



def table(n):
    for i in range(1, 11):
        print(f"{n} * {i} = {n*i}")
table(7)
# 7 x 1 = 7
# ...
# 7 x 10 = 70



def is_perfect(n):
    total = 0
    for i in range(1, n):
        if n % i == 0:
            total += i
    return n == total


print(is_perfect(6))    # True   (1+2+3)
print(is_perfect(28))   # True
print(is_perfect(12))   # False
print(is_perfect(1))    # False


def gcd_brute(n1, n2):
    largest_divisor = 0
    for i in range(1, min(n1,n2)+1):
        if n1 % i == 0 and n2 % i == 0:
            if i > largest_divisor:
                largest_divisor = i
    return largest_divisor

print(gcd_brute(12, 18))     # 6
print(gcd_brute(1071, 462))  # 21
print(gcd_brute(7, 13))      # 1
print(gcd_brute(15, 5))      # 5   ← argument order shouldn't matter


def gcd_euclid(a, b):
    while b != 0:
        a, b = b, a % b
    return a

print(gcd_euclid(12, 18))     # 6
print(gcd_euclid(1071, 462))  # 21
print(gcd_euclid(7, 13))      # 1
print(gcd_euclid(15, 5))      # 5