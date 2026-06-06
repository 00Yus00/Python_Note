# 模拟用户登录操作
i = 0  # 初始化变量
while i < 3:  # 判断语句
    name = input('请输入您的用户名：')
    password = eval(input('请输入您的密码：'))
    if name == 'yus' and password == 123456:
        print('登录成功')  # 需要改变循环变量退出循环
        i = 8  # 改变变量
    else:
        print('用户名或密码错误，还有', 2 - i, '次机会')
        i += 1
