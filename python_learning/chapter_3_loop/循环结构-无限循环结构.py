# （1）初始化变量
answer = input('今天上课吗y/n：')
while answer == 'y':  # （2）条件判断
    print('好好学习，天天向上')  # （3）语句块
    answer = input('今天上课吗y/n：')  # （4）改变变量
print('-' * 8)

# 无限循环实现累加和
s = 0
i = 1
while i <= 10:
    s += i
    i += 1
    print(s)
print('1-10之间的累加和为：', s)

print('-' * 8)
