# 变量：是内存中带有标签的一个盒子，需要把数据放进去
# name = "玛丽亚"  其中name是变量名 '=' 是赋值运算符 玛丽亚是值
# name中存储的是id值

name = "玛丽亚"
print(name)
print("标识:", id(name))
print("类型:", type(name))
print("值:", name)

# 当多次赋值，变量名会指向新的空间
name = "旺旺"
print(name)
print("标识:", id(name))  # id是查看对象的内存地址的
print("类型:", type(name))
print("值:", name)
print("***************")

name = 8
print(name)
print('标识:', id(name))
print('类型:', type(name))
print('值:', name)

# python中允许多个变量指向一个值
no = number = 10
print(id(number))
print(id(no))  # 值一样时id就一样
# 变量名必须是一个有效的标识符
# 变量名不能使用python的保留字
# 谨慎使用容易引起歧义的字母I与O
# 应选择有意义的单词作为变量名

# 常量：就是在程序运行过程中，不允许改变的量
# 规则：全部使用大写字母和下划线命名
pi = 3.14  # 命名了一个变量
PI = 3.14  # 命名了一个常量，约定的一件事情
pi = 3.1415926
PI = 3.1415926
print(PI)
