# 赋值运算符的顺序 从左到右

a = b = c = d = 100  # 链式赋值
print(a, b, c, d)
a, b, c, d = 'room'  # 字符串分解赋值
print(a, b, c, d)

print('-' * 10)
name = input('请输入您的姓名：')
age = eval(input('请输入您的年龄：'))  # eval将字符串的引号去掉，一般是用来将输入的数字转换为整数
print('年龄：', age, type(age))
print('姓名：', name)
