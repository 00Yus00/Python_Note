# 转义字符
# \+ 转义功能的首字母
print("hello\nword")  # n->newline的首字母
print("hello\tword")  # 一组四个空格的位置
print("helloooo\tword")  # 制表位的影响导致上一个控了四个格
print("hello\rword")  # \r是回车，hello被word覆盖
print("hello\bword")  # \b是退一个格，将o退没

# 输出网址时\\会默认输出一个\
print("http:\\www.baidu.com")
print("http:\\\\www.baidu.com")  # 打\\\\输出就是\\

# 原字符，不希望字符串中的转义字符起作用，就使用原字符，就是在字符串之前加上r或R
print(r"hello\nword")

# 注意最后一个字符不能是\一个斜杠,但可以是\\两斜杠
print("hello word\\")

# 8bit=1bye(字节) 1024bye=1kB 1024kB=1MB 1024MB=1GB
# 8bit是八位二进制，可以表示256种状态，计算机只可以识别二进制码 """
