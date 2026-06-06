print('给出两个数，我将帮你做除法')
print('输入q退出程序')
while True:
    A = input('请给出第一个数字：')
    B = input('请给出第二个数字：')
    if A == 'q' or B == 'q':
        break
    try:
        answer = eval(A) / eval(B)
    except ZeroDivisionError:
        print('除数不能为零！请重新输入')
    else:
        print(answer)
