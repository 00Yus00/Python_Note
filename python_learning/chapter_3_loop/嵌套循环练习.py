# 目标：输出一个三行的金字塔形
# 外部循环控制行数，内部循环控制输出内容
print('----自己写的----')
i = 0
while i < 3:
    i += 1
    for n in '*':
        print(' ' * (3 - i) + (i * 2 - 1) * n, end='')  # 如果不加end的话会，print后会自动换行
    print()  # 什么都不写就是执行换行操作
print('----------------')

# 全部用for去写，三行四列
for i in range(1, 4):
    for j in range(1, 5):
        print('*', end='')  # 改变了结束符，是一个空字符串
    print()  # 什么都不写就是执行换行操作
print('-' * 16)
# 输出一个直角三角形
print('----自己写的----')
i = 0
while i < 3:
    i += 1
    for n in '*':
        print(i * n)
print('-' * 16)

for i in range(1, 6):
    for j in range(1, i + 1):  # 每行输出*的个数与行数一样，range(1,2),range(1,3)
        print('*', end='')
    print()
print('-' * 16)

# 输出倒直角三角形
for i in range(1, 6):
    for j in range(1, 7 - i):
        print('*', end='')
    print()

print('-' * 16)

# 输出一个等腰三角形
'''
原理
---*---
--***--
-*****-
*******
'''
for i in range(1, 6):
    for j in range(1, 6 - i):
        print(' ', end='')
    for k in range(1, i * 2):
        print('*', end='')
    print()
