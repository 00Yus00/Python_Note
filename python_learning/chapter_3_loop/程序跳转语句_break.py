# break：只能在循环语句中使用，通常与if一起搭配使用
# 目的：计算1-100之间累加和超过200的数和值
s = 0
i = 0
while i < 101:
    s += i
    if s > 200:
        print(i)
        print(s)
        break
    i += 1

print('-' * 16)

'''
用break实现模拟用户登陆
i=0 #初始化变量
while i<3: #判断语句
    name=input('请输入您的用户名：')
    password=eval(input('请输入您的密码：'))
    if name=='yus' and password==123456:
        print('登录成功')#需要改变循环变量退出循环
        i=8 #改变变量
    else:
        print('用户名或密码错误，还有',2-i,'次机会')
        i+=1
'''
i = 0  # 初始化变量
while i < 3:  # 判断语句
    name = input('请输入您的用户名：')
    password = eval(input('请输入您的密码：'))
    if name == 'yus' and password == 123456:
        print('登录成功')  # 需要改变循环变量退出循环
        break  # 直接退出
    else:
        print('用户名或密码错误，还有', 2 - i, '次机会')
        i += 1
else:  # 与while对应的else
    print('三次均输入错误')

print('-' * 16)

for i in range(3):  # 使用遍历循环去遍历
    name = input('请输入您的用户名：')
    password = eval(input('请输入您的密码：'))
    if name == 'yus' and password == 123456:
        print('登录成功')  # 需要改变循环变量退出循环
        break  # 直接退出
    else:
        print('用户名或密码错误，还有', 2 - i, '次机会')
        i += 1
else:  # 与while对应的else
    print('三次均输入错误')
