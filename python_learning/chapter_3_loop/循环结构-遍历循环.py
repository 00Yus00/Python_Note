# 遍历字符串
for i in 'hello':
    print(i)
print('-' * 8)
# range函数，产生一个[n,m)的整数序列
for i in range(1, 11):
    # print(i)
    if i % 2 == 0:
        print(i, '是偶数')
print('-' * 8)
# 计算1-10之间的累加和
s = 0
for i in range(1, 11):
    s += i
print('一到十之间的累加和是：', s)
