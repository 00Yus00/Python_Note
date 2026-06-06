# 产生随机数，random函数是一种内置的函数
import random

rand = random.randint(1, 100)  # 随机产生一个包含1和100的整数
print(rand)
count = 1  # 记录猜的次数
while count < 11:
    number = eval(input('please guess the number:'))
    if number == rand:
        print('right!')
        break
    elif number > rand:
        print('big')
    elif number < rand:
        print('small')
    count += 1
print('The number of guesses is', count)
