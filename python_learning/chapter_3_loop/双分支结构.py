# 双分支结构if else的语法结构，是一种二选一结构
n = eval(input('请输入一个整数：'))
if n % 2:  # n%2的余数，0的布尔值是Flase
    print('您输入的是一个奇数')
else:
    print('您输入的是一个偶数')

print('----以上代码可以使用条件表达式进行简化----')
# 简化1
result = '您输入的是一个奇数' if n % 2 else '您输入的是一个偶数'
print(result)
# 简化2
print('您输入的是一个奇数' if n % 2 else '您输入的是一个偶数')
