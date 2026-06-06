def get_formatted_name(first, last):
    # 生成规范格式的姓名
    full_name = f"{first} {last}"
    return full_name.title()


# 使用函数简单的实现用户输入名字之后的
'''
first_name = input('请告诉我您的英文名字\n\t姓：')
last_name = input('\t名：')
print('Hello!', get_formatted_name(first_name, last_name))
'''
