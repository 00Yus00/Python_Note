from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QSplitter,
    QHBoxLayout, QGridLayout, QSlider, QLabel, QGroupBox, QDoubleSpinBox,
    QPushButton, QColorDialog, QCheckBox, QScrollArea, QPlainTextEdit
)
from PySide6.QtCore import Qt, QTimer, Signal, QPoint
from PySide6.QtGui import QColor, QFont, QPainter
from PySide6.QtOpenGLWidgets import QOpenGLWidget


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hello World")
        self.setGeometry(100, 100, 1200, 800)

        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # 主布局为垂直布局
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)  # 移除边距
        main_layout.setSpacing(0)  # 移除间距

        # 顶部参数小屏幕行
        param_layout = QHBoxLayout()
        param_layout.setContentsMargins(10, 10, 10, 10)  # 适当内边距
        param_layout.setSpacing(15)  # 屏幕之间间距

        # 创建四个小屏幕（这里用 QLabel 并设置样式，也可用 QLCDNumber）
        self.param_displays = []
        for i in range(4):
            display = QLabel(f"参数{i + 1}: 0.00")
            display.setAlignment(Qt.AlignCenter)
            display.setStyleSheet("""
                        QLabel {
                            background-color: #1a2a3a;
                            color: #00ffcc;
                            border: 2px solid #3498db;
                            border-radius: 8px;
                            font: bold 16px;
                            padding: 10px;
                        }
                    """)
            display.setMinimumHeight(40)  #
            display.setMaximumHeight(40)
            param_layout.addWidget(display)
            self.param_displays.append(display)

        # 将参数行布局加入主布局
        main_layout.addLayout(param_layout)

        # 显示区域为水平布局
        display_layout = QHBoxLayout()
        display_layout.setContentsMargins(10, 0, 10, 10)  # 设置布局的外边框边距，左、上、右、下
        display_layout.setSpacing(10)  # 设置布局内相邻子控件之间的间距

        # 创建 QSplitter
        splitter = QSplitter(Qt.Horizontal)

        # 创建占位QPlainTextEdit
        plaintext = QPlainTextEdit()
        splitter.addWidget(plaintext)

        # 创建滚动条区域
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)  # 允许内容调整大小
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)  # 禁用水平滚动条
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)  # 按需显示垂直滚动条
        self.scroll_area.setStyleSheet("""
                    QScrollArea {
                        border: none;
                        background-color: #2c3e50;
                    }
                    QScrollBar:vertical {
                        border: none;
                        background: #2c3e50;
                        width: 10px;
                        margin: 0px;
                    }
                    QScrollBar::handle:vertical {
                        background: #3498db;
                        border-radius: 5px;
                        min-height: 20px;
                    }
                    QScrollBar::handle:vertical:hover {
                        background: #2980b9;
                    }
                    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                        border: none;
                        background: none;
                    }
                """)

        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setContentsMargins(5, 5, 5, 5)
        scroll_layout.setSpacing(5)

        # 向 scroll_layout 中添加你需要的子控件（示例）
        scroll_layout.addWidget(QLabel("示例内容1"))
        scroll_layout.addWidget(QLabel("示例内容2"))
        scroll_layout.addWidget(QLabel("示例内容3"))
        scroll_layout.addWidget(QLabel("示例内容4"))
        scroll_layout.addWidget(QLabel("示例内容5"))
        scroll_layout.addWidget(QLabel("示例内容1"))
        scroll_layout.addWidget(QLabel("示例内容2"))
        scroll_layout.addWidget(QLabel("示例内容3"))
        scroll_layout.addWidget(QLabel("示例内容4"))
        scroll_layout.addWidget(QLabel("示例内容5"))

        # 创建一个显示组
        display_group1 = QGroupBox("显示控制")

        # 创建一个grid布局
        group1_layout = QGridLayout()  # 改为QGridLayout
        group1_layout.setSpacing(20)  # 设置间距

        # 创建显示组中内容
        self.eye_checkbox = QCheckBox("显示眼球")
        self.eye_checkbox.setChecked(True)
        group1_layout.addWidget(self.eye_checkbox, 0, 0)  # 第0行，第0列

        self.muscles_checkbox = QCheckBox("显示肌肉")
        self.muscles_checkbox.setChecked(True)
        group1_layout.addWidget(self.muscles_checkbox, 0, 1)  # 第0行，第1列

        self.points_checkbox = QCheckBox("显示关键点")
        self.points_checkbox.setChecked(True)
        group1_layout.addWidget(self.points_checkbox, 1, 0)  # 第1行，第0列

        self.grid_checkbox = QCheckBox("显示网格")
        self.grid_checkbox.setChecked(True)
        group1_layout.addWidget(self.grid_checkbox, 1, 1)  # 第1行，第1列

        # 将显示组设置为grid
        display_group1.setLayout(group1_layout)

        # 在scroll_layout添加显示组1
        scroll_layout.addWidget(display_group1)

        self.scroll_area.setWidget(scroll_content)  # 设置滚动区域的内容

        # 将滚动区域添加到 QSplitter
        splitter.addWidget(self.scroll_area)

        # 设置 QSplitter 的初始大小比例
        splitter.setSizes([600, 200])  # QPlainTextEdit 占 3/4，QScrollArea 占 1/4

        # 将 QSplitter 添加到显示布局
        display_layout.addWidget(splitter)

        # 将显示布局加入主布局（它会自动占据剩余空间）
        main_layout.addLayout(display_layout)


# 主函数入口
if __name__ == '__main__':
    # 创建QApplication实例
    app = QApplication([])

    # 实例化计算器窗口
    wind = MainWindow()
    # 显示窗口
    wind.show()

    # 进入应用程序主循环
    app.exec()
