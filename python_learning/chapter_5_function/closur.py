# # 函数的闭包，通俗理解就是在内部函数访问外部函数的变量
# A = 10
# B = 20  # 此处为全局变量，一般不会在代码运行中发生改变
# C = 0
# D = 0
# def plus_two_numbers(num1, num2):
#     print(A-B)  # 函数内部可直接访问到全局变量
#     # A = num1 + num2  # 如果在函数内部对变量进行赋值，Python 会将其视为局部变量
#     # B = num1 - num2  # 进而导致报错在print(A-B)
#     return num1 + num2
#
# print(plus_two_numbers(C, D))

# 函数的闭包，通俗理解就是在内部函数访问外部函数的变量
# A = 10
# B = 20  # 此处为全局变量，一般不会在代码运行中发生改变
#
# def plus_two_numbers(num1, num2):
#     global A,B  # 声明了全局变量后，就可以在函数中对其进行重新赋值
#     print(A-B)
#     A = num1 + num2  # 如果在函数内部对变量进行赋值，Python 会将其视为局部变量
#     B = num1 - num2  # 进而导致报错在print(A-B)
#     return num1 + num2
#
# C = plus_two_numbers(A, B)
# print(C)

# def func():
#     a = 0
#     def inner():
#         nonlocal a  # 声明外部函数的局部变量
#         a += 1
#         return a
#     return inner
#
# c = func()
# c()
# print(c())

def fun1():
    a = 0

    def fun2():
        nonlocal a
        a += 1
        return a

    return fun2


c = fun1()
print(c())
print(c())
print(c())
for i in range(10):
    c()
print(c())
