from pathlib import Path
import json

path = Path('username.json')
if path.exists():
    contents = path.read_text()  # 读取文件内容
    username = json.loads(contents)  # 读取json文件,注意loads
    print(f'Welcome back,{username}!')
else:
    username = input("What's your name?")
    contents = json.dumps(username)  # 转换成json格式,注意
    path.write_text(contents)
    print(f'Hellp {username}, I will remember you next time!')
