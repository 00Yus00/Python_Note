# **使用open函数对文本对象进行操作**
# 将数据输出文件中，注意点1.所指定的盘符存在，2.使用file= fp
fp = open('/chapter_1_open/test.txt', 'a+')
# 基本使用格式：open(file, mode)
# mode：文件打开模式。常见的模式包括：
# 'r'：只读模式（默认模式）。
# 'w'：只写模式，文件不存在则创建，存在则覆盖。
# 'x'：只写模式，文件不存在则创建，存在则抛出异常。
# 'a'：追加模式，文件不存在则创建，存在则在文件末尾追加。
# 't'：文本模式（默认模式）。
# 'b'：二进制模式。
# '+'：更新模式，可读写。
"""
open 函数支持的文件类型及模式
 **文本文件**（如 `.txt`、`.csv`、`.json` 等）：
  - `'r'`：只读模式（默认）。
  - `'w'`：只写模式，覆盖文件。
  - `'a'`：追加模式，不覆盖文件。
  - 示例：`open('example.txt', 'r')`

- **二进制文件**（如 `.jpg`、`.png`、`.mp3` 等）：
  - `'rb'`：只读二进制模式。
  - `'wb'`：只写二进制模式，覆盖文件。
  - `'ab'`：追加二进制模式，不覆盖文件。
  - 示例：`open('example.jpg', 'rb')`

- **特定格式文件**（如 `.csv`、`.json`、`.xml` 等）：
  - 使用标准库（如 `csv`、`json`、`xml.etree.ElementTree`）处理。
  - 示例：`json.load(open('example.json', 'r'))`

- **其他文件类型**（如 `.docx`、`.xlsx` 等）：
  - 需要额外库（如 `python-docx`、`openpyxl`）处理。
  - 示例：`Document('example.docx')`
"""
print('Hello word!\nThis is my first code.', file=fp)
fp.close()
# 这行代码关闭了文件。关闭文件是重要的，因为它释放了与文件相关的系统资源。
# 在完成文件操作后关闭文件是一个良好的做法，以确保更改已保存并释放了资源。

# -----------------------------------

# **使用pathlib.Path.open函数对文本对象进行操作，适用于python3.4+**
from pathlib import Path

path = Path('test.txt')
contents = path.read_text()
contents = contents.rstrip()  # read_text返回的字符串末尾有空格，这里删掉
print(contents)
# 不进行换行输出（输出内容在一行当中）
