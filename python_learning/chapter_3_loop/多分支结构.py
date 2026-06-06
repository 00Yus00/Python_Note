# 多分支结构可以没有else
score = eval(input('请输入您的成绩:'))
if score < 0 or score > 100:  # 用or或and去连接多个选择条件
    print('成绩有误！')
elif 0 <= score < 60:
    print('不及格')
elif 60 <= score <= 100:
    print('及格')
# 单分支、双分支、多分支在实际开发中是可以互相嵌套使用的
