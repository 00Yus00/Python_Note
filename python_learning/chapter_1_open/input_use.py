# input函数
fp = open('input.txt', 'a+')
name = input('请输入您的姓名：')
print('我的姓名是：' + name, file=fp)
fp.close()
# input默认情况下，不论输入的是什么类型的数据都会按照字符串去处理
# 如果想要输入整数类型数据，需要用到int函数
"""
num=input('请输入一个数字：') # 此时num还是字符串
print('您输入的数字为：'+num)

num=int(num)# 使用内置函数int将num转换成整数类型
print('您输入的数字是：',num) # 整数是不能用+去连接的，需要用,
"""
