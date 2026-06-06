# 导入PySide6中的QtWidgets模块，用于创建用户界面组件
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit


# 创建主应用程序类
class Calculator(QWidget):
    # 初始化方法
    def __init__(self):
        # 调用父类构造函数
        super().__init__()

        # 设置窗口标题
        self.setWindowTitle('简易计算器')

        # 创建垂直布局管理器，用于组织界面元素
        layout = QVBoxLayout()

        # 创建显示结果的文本框
        self.result_display = QLineEdit()
        # 设置文本框只读，防止用户直接修改
        self.result_display.setReadOnly(True)
        # 将文本框添加到布局中
        layout.addWidget(self.result_display)

        # 定义按钮标签列表
        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['0', '.', '=', '+'],
            ['C']  # 清零按钮
        ]

        # 遍历按钮列表，创建并设置每个按钮
        for row in buttons:
            # 创建水平布局管理器，用于排列同一行的按钮
            row_layout = QHBoxLayout()

            for button_text in row:
                # 创建按钮对象
                button = QPushButton(button_text)
                # 绑定点击事件处理器
                button.clicked.connect(self.on_button_click)
                # 将按钮添加到当前行布局
                row_layout.addWidget(button)

            # 将当前行布局添加到主布局
            layout.addLayout(row_layout)

        # 应用布局
        self.setLayout(layout)

    # 按钮点击事件处理器
    def on_button_click(self):
        # 获取发送信号的对象（即被点击的按钮）
        sender = self.sender()
        # 获取按钮上的文本
        text = sender.text()

        # 根据按钮文本执行相应操作
        if text == '=':
            # 如果是等于号，尝试计算表达式的结果
            try:
                result = eval(self.result_display.text())
                # 更新结果显示
                self.result_display.setText(str(result))
            except Exception as e:
                # 如果发生错误，显示错误信息
                self.result_display.setText('Error')
        elif text == 'C':
            # 如果是清零按钮，清除显示内容
            self.result_display.clear()
        else:
            # 对于其他按钮，将其文本追加到显示区
            current_text = self.result_display.text()
            new_text = current_text + text
            self.result_display.setText(new_text)


# 主函数入口
if __name__ == '__main__':
    # 创建QApplication实例
    app = QApplication([])

    # 实例化计算器窗口
    calc = Calculator()
    # 显示窗口
    calc.show()

    # 进入应用程序主循环
    app.exec()
