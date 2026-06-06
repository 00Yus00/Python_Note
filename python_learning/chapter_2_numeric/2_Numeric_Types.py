# 数据类型：常见类型int整数 float浮点类型（带小数点的） bool布尔类型(True,False) str字符串类型
# 整数 python默认整数是十进制
n1 = 76
print(n1, type(n1))
print("十进制", 87)
print("二进制", 0b10101111)
print("八进制", 0o176)
print("十六进制", 0x1eaf)

# 浮点类型 表示带有小数点的数值，由整数部分和小数部分组成
x = 10
y = 10.0
print('x的数据类型', type(x))
print('y的数据类型', type(y))
# 浮点类型还可以用科学技术法去表示
z = 10e3
print('z的数据类型是', z, type(z))
print(0.1 + 0.2)  # 浮点数运算会增加不确定的尾数
print(round(0.1 + 0.2, 1))  # round(x+y,1)保留一位小数

print(type(16 / 2))  # 结果是是浮点数
print(type(16 // 2))  # 结果是是整数
