# 保留字 指在python中被赋予特定意义的一些单词，在开发程序时，
# 不可以把这些保留字作为变量、函数、类、模块和其它对象的名称来使用
import keyword

# import 查询python中的保留字
print(keyword.kwlist)  # 保留字严格区分大小写
print(len(keyword.kwlist))  # 获取保留字的个数
