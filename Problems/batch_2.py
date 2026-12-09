# def reverse_number(n):
#     result = 0
#     while n != 0:
#         last_digit = n%10
#         result = result * 10 + last_digit
#         n = n//10
#     return result
# print(reverse_number(1234))   # 4321
# print(reverse_number(500))    # 5
#
# def is_palindrome(n):
#     answer = reverse_number(n)
#     return answer == n
# print(is_palindrome(121))  # True
# print(is_palindrome(123))  # False
#
#
# def digit_sum(n):
#     answer = 0
#     while n != 0:
#         last_digit = n % 10
#         answer += last_digit
#         n = n // 10
#     return answer
#
# print(digit_sum(1234))   # 10
# print(digit_sum(999))    # 27
# print(digit_sum(0))      # 0
#
#
# def digit_sum_repeated(n):
#     while n >= 10:
#         n = digit_sum(n)
#     return n
#
# print(digit_sum_repeated(9875))   # 2   (9875 → 29 → 11 → 2)
# print(digit_sum_repeated(999))    # 9
# print(digit_sum_repeated(10))     # 1   ← boundary check
#
#
#
def count_digits(n):
    count = 0
    while n != 0:
        n = n//10
        count += 1
    return count
#
# print(count_digits(4156))   # 4
# print(count_digits(7))      # 1
# print(count_digits(100))    # 3
#
# # def is_armstrong(n):
# #
# #
# #
# # print(is_armstrong(153))    # True
# # print(is_armstrong(9474))   # True
# # print(is_armstrong(100))    # False
# # print(is_armstrong(5))      # True
#
# def max_digit(n):
#     max_digit = 0
#     while n != 0:
#         last_digit = n % 10
#         n = n // 10
#         if last_digit > max_digit:
#             max_digit = last_digit
#     return max_digit
# print(max_digit(3947))   # 9
# print(max_digit(111))    # 1
# print(max_digit(520))    # 5

def is_armstrong(num):
    org_num = num
    answer = 0
    power = count_digits(num)

    while num != 0:
        last_digit = num%10
        answer += last_digit**power
        num = num // 10

    return answer == org_num

print(is_armstrong(153))  # True
print(is_armstrong(9474))  # True
print(is_armstrong(100))  # False
print(is_armstrong(5))  # True