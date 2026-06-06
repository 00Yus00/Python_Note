from pathlib import Path
import json


def greet_user():
    """问候用户，输出问候。"""
    path = Path('username.json')
    if path.exists():
        contents = path.read_text()  # 读取文件内容
        username = json.loads(contents)  # 读取json文件,注意loads
        print(f'Welcome back,{username}!')
    else:
        username = input("What's your name?")
        contents = json.dumps(username)  # 转换成json格式,注意dumps
        path.write_text(contents)
        print(f'Hellp {username}, I will remember you next time!')


greet_user()
# 所谓重构，便是把复杂的代码解构成各个功能单一但明确的函数，再通过主函数调用增强代码可读性
