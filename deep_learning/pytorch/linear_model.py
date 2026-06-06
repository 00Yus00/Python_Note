# This code is aimed to create a linear model
import numpy as np

x = [1.0, 2.0, 3.0]
y = [3.0, 6.0, 9.0]


def forward(x, w):
    y_pred = x * w
    return y_pred


def loss(y, y_pred):
    return (y_pred - y) ** 2


for w in np.arange(2, 4, 0.2):  # 使用穷举法找到w
    y_preds = []
    l = 0
    n = 0
    for x_example in x:
        y_pred = forward(x_example, w)
        y_preds.append(y_pred)
    for y_example in y:  # 使用x, y in zip(x, y)
        loss_num = loss(y_example, y_preds[n])
        l = l + loss_num
        n = n + 1
    print("w={}, loss={}".format(w, l))
    if l < 0.01:
        break
