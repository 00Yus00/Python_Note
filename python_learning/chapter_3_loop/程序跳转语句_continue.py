# continue:跳出当前循环步开始下一个循环步
# 目标：实现100以内的偶数和
s = 0
i = 1
while i < 101:
    if i % 2 == 1:  # 奇数
        i += 1
        continue  # 跳过后的代码
    s += i
    i += 1
print(s)

# 空语句pass
