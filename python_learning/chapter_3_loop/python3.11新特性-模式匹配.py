# 类似于switch的功能只有在3.11新版中才有的特性

"""
score = input('请输入您的成绩等级：')
match score:
    case 'A':
        print('优秀')
    case 'B':
        print('良好')
"""

# 输入不区分大小写
score = input('请输入您的成绩等级：').upper()  # 将输入转换为大写
match score:
    case 'A':
        print('优秀')
    case 'B':
        print('良好')
    case 'C':
        print('中等')
    case 'D':
        print('及格')
    case 'F':
        print('不及格')
    case _:  # 默认分支
        print('输入的成绩等级无效')
