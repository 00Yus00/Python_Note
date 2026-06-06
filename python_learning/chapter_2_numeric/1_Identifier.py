# 标识符：变量、函数、类、模块和其他对象起的名字就叫做标识符
# 规则： 字符（英文、中文，但不建议是中文）、数字、下划线_
#       不能以数字开头
#       不能是保留字
#       严格区分大小写
#       以下划线开头的标识符有特殊意义，一般要避免使用相似的符号

# 测试变量名是否合法

def if_valid_identifier(name):
    try:
        # exec()是Python的内置函数，用于动态执行字符串形式的Python代码。
        exec(f'{name} = None')  # 尝试给变量name赋值None
        return True
    except:
        return False


while True:
    name = input("输入测试变量名，输入'quit'退出：")
    if name == 'quit':
        break
    else:
        print(if_valid_identifier(name))
