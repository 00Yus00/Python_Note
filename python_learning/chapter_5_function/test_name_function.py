from name_function import get_formatted_name


def test_first_last_name():
    # 能够正确处理的像 jin yus这样的名字吗
    formatted_name = get_formatted_name('jin', 'yus')
    assert formatted_name == 'Jin Yus'
# 在终端中运行，先通过cd /Users/yusj/box/python_code/First_python/chapter_5_function
# 再在终端输入pytest，执行测试。
