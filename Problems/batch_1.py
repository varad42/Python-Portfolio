# def is_prime(n):
#     factors = []
#     for i in range(1, n+1):
#         if n % i == 0:
#             factors.append(i)
#         else:
#             continue
#     if len(factors) == 2:
#         return True
#     else:
#         return False
#
#
# print(is_prime(2))  # True
# print(is_prime(17))  # True
# print(is_prime(1))  # False
# print(is_prime(25))  # False
# print(is_prime(100))  # False


# def primes_in_range(s, e):
#     prime_no = []
#     for i in range(s, e+1):
#         factors = []
#         for j in range(1, i+1):
#             if i%j == 0:
#                 factors.append(j)
#
#         if len(factors) == 2:
#             prime_no.append(i)
#     return prime_no
#
# print(primes_in_range(10, 30))   # [11, 13, 17, 19, 23, 29]
# print(primes_in_range(1, 10))    # [2, 3, 5, 7]
# print(primes_in_range(24, 28))   # []


# def factorial(n):
#     answer = 1
#     for i in range(1, n+1):
#         answer = i * answer
#     return answer
#
#
# print(factorial(0))   # 1
# print(factorial(1))   # 1
# print(factorial(5))   # 120
# print(factorial(7))   # 5040


def factorial_recursive(n, result = 1):
    if n == 0:
        return result
    return n * factorial_recursive(n-1)
print(factorial_recursive(0))   # 1
print(factorial_recursive(5))   # 120



def fibonacci(n):
    result = []
    a = 0
    b = 1
    while len(result) < n:
        result.append(a)
        a, b = b, a + b
    return result

print(fibonacci(7))   # [0, 1, 1, 2, 3, 5, 8]
print(fibonacci(1))   # [0]
print(fibonacci(0))   # []