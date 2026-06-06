import sys
import math
import numpy as np
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QSlider, QLabel, QGroupBox, QDoubleSpinBox,
    QPushButton, QColorDialog
)
from PySide6.QtCore import Qt, QTimer, Signal, QPoint
from PySide6.QtGui import QColor, QFont, QPainter
from PySide6.QtOpenGLWidgets import QOpenGLWidget
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *


class OpenGLWidget(QOpenGLWidget):
    """自定义OpenGL渲染窗口"""

    def __init__(self, parent=None):
        super().__init__(parent)
        # 初始化相机参数
        self.last_pos = QPoint()  # 上次鼠标位置
        self.rotation_x = 30  # X轴旋转角度
        self.rotation_y = 45  # Y轴旋转角度
        self.zoom = -5.0  # 相机距离（负数表示在物体后方）

        # 球体参数
        self.sphere_radius = 1.0  # 球体半径
        self.center_x = 0.0  # 中心X坐标
        self.center_y = 0.0  # 中心Y坐标
        self.center_z = 0.0  # 中心Z坐标

        # 颜色参数
        self.sphere_color = [1.0, 0.0, 0.0]  # RGB 红色
        self.bg_color = [0.1, 0.1, 0.1]  # 背景色 深灰色

        # 初始化网格参数
        self.show_grid = True

        # 设置焦点以接收鼠标事件
        self.setFocusPolicy(Qt.StrongFocus)

    def initializeGL(self):
        """初始化OpenGL"""
        # 设置清除颜色（背景色）
        glClearColor(self.bg_color[0], self.bg_color[1], self.bg_color[2], 1.0)

        # 启用深度测试（用于正确的遮挡关系）
        glEnable(GL_DEPTH_TEST)

        # 启用光照
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)

        # 设置光源位置和属性
        glLightfv(GL_LIGHT0, GL_POSITION, [1.0, 1.0, 1.0, 0.0])
        glLightfv(GL_LIGHT0, GL_AMBIENT, [0.3, 0.3, 0.3, 1.0])
        glLightfv(GL_LIGHT0, GL_DIFFUSE, [0.8, 0.8, 0.8, 1.0])
        glLightfv(GL_LIGHT0, GL_SPECULAR, [0.5, 0.5, 0.5, 1.0])

        # 启用材质属性
        glEnable(GL_COLOR_MATERIAL)
        glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

        # 设置材质光泽度
        glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, [0.5, 0.5, 0.5, 1.0])
        glMateriali(GL_FRONT_AND_BACK, GL_SHININESS, 100)

        # 启用平滑着色
        glShadeModel(GL_SMOOTH)

    def resizeGL(self, width, height):
        """调整窗口大小时调用"""
        if height == 0:
            height = 1

        # 设置视口
        glViewport(0, 0, width, height)

        # 设置投影矩阵
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()

        # 设置透视投影（视角，宽高比，近平面，远平面）
        gluPerspective(45, width / height, 0.1, 100.0)

        # 切换到模型视图矩阵
        glMatrixMode(GL_MODELVIEW)

    def paintGL(self):
        """渲染场景"""
        # 清除颜色和深度缓冲区
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # 重置模型视图矩阵
        glLoadIdentity()

        # 设置相机位置（观察变换）
        glTranslatef(0.0, 0.0, self.zoom)  # 移动相机
        glRotatef(self.rotation_x, 1.0, 0.0, 0.0)  # X轴旋转
        glRotatef(self.rotation_y, 0.0, 1.0, 0.0)  # Y轴旋转

        # 绘制坐标轴
        self.draw_axes()

        # 绘制网格
        if self.show_grid:
            self.draw_grid()

        # 绘制球体
        self.draw_sphere()

    def draw_axes(self):
        """绘制坐标轴"""
        # 保存当前颜色设置
        glDisable(GL_LIGHTING)  # 暂时关闭光照，使颜色更鲜明

        # X轴 - 红色
        glColor3f(1.0, 0.0, 0.0)
        glBegin(GL_LINES)
        glVertex3f(-10.0, 0.0, 0.0)
        glVertex3f(10.0, 0.0, 0.0)
        glEnd()

        # Y轴 - 绿色
        glColor3f(0.0, 1.0, 0.0)
        glBegin(GL_LINES)
        glVertex3f(0.0, -10.0, 0.0)
        glVertex3f(0.0, 10.0, 0.0)
        glEnd()

        # Z轴 - 蓝色
        glColor3f(0.0, 0.0, 1.0)
        glBegin(GL_LINES)
        glVertex3f(0.0, 0.0, -10.0)
        glVertex3f(0.0, 0.0, 10.0)
        glEnd()

        # 重新启用光照
        glEnable(GL_LIGHTING)

    def draw_grid(self):
        """绘制参考网格"""
        glDisable(GL_LIGHTING)
        glColor3f(0.5, 0.5, 0.5)  # 灰色网格

        grid_size = 10
        step = 0.5

        glBegin(GL_LINES)
        # 绘制X方向的线
        for i in range(-grid_size, grid_size + 1):
            if i != 0:  # 跳过轴线，轴线已经单独绘制
                glVertex3f(i, -grid_size, -grid_size)
                glVertex3f(i, -grid_size, grid_size)
                glVertex3f(i, grid_size, -grid_size)
                glVertex3f(i, grid_size, grid_size)

        # 绘制Z方向的线
        for i in range(-grid_size, grid_size + 1):
            if i != 0:
                glVertex3f(-grid_size, -grid_size, i)
                glVertex3f(grid_size, -grid_size, i)
                glVertex3f(-grid_size, grid_size, i)
                glVertex3f(grid_size, grid_size, i)
        glEnd()

        glEnable(GL_LIGHTING)

    def draw_sphere(self):
        """绘制球体"""
        # 保存当前矩阵状态
        glPushMatrix()

        # 平移球体到指定位置
        glTranslatef(self.center_x, self.center_y, self.center_z)

        # 设置球体颜色
        glColor3f(self.sphere_color[0], self.sphere_color[1], self.sphere_color[2])

        # 创建Quadric对象用于绘制球体
        quadric = gluNewQuadric()

        # 设置法线生成（影响光照效果）
        gluQuadricNormals(quadric, GLU_SMOOTH)

        # 设置纹理生成（如果启用了纹理）
        gluQuadricTexture(quadric, GL_TRUE)

        # 绘制球体（半径，切片数，堆叠数）
        # 更多的切片和堆叠使球体更平滑，但会消耗更多性能
        gluSphere(quadric, self.sphere_radius, 64, 64)

        # 删除Quadric对象释放内存
        gluDeleteQuadric(quadric)

        # 恢复矩阵状态
        glPopMatrix()

    def mousePressEvent(self, event):
        """鼠标按下事件"""
        self.last_pos = event.position().toPoint()

    def mouseMoveEvent(self, event):
        """鼠标移动事件（用于旋转视角）"""
        # 只在左键按下时旋转
        if event.buttons() == Qt.LeftButton:
            current_pos = event.position().toPoint()
            dx = current_pos.x() - self.last_pos.x()
            dy = current_pos.y() - self.last_pos.y()

            # 根据鼠标移动更新旋转角度
            self.rotation_y += dx * 0.5
            self.rotation_x += dy * 0.5

            # 限制X轴旋转角度避免翻转
            if self.rotation_x > 90:
                self.rotation_x = 90
            elif self.rotation_x < -90:
                self.rotation_x = -90

            self.update()  # 触发重绘
            self.last_pos = current_pos

    def wheelEvent(self, event):
        """鼠标滚轮事件（用于缩放）"""
        # 获取滚轮滚动的角度
        delta = event.angleDelta().y() / 120  # 通常每次滚动120度
        self.zoom += delta * 0.5

        # 限制缩放范围
        if self.zoom > -1.0:
            self.zoom = -1.0
        elif self.zoom < -15.0:
            self.zoom = -15.0

        self.update()  # 触发重绘

    def update_sphere_radius(self, radius):
        """更新球体半径"""
        self.sphere_radius = radius
        self.update()

    def update_center_position(self, x, y, z):
        """更新球体中心位置"""
        self.center_x = x
        self.center_y = y
        self.center_z = z
        self.update()

    def update_sphere_color(self, color):
        """更新球体颜色"""
        self.sphere_color = [color.redF(), color.greenF(), color.blueF()]
        self.update()

    def toggle_grid(self, show):
        """切换网格显示"""
        self.show_grid = show
        self.update()


class MainWindow(QMainWindow):
    """主窗口类"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("3D球体可视化程序")
        self.setGeometry(100, 100, 1200, 800)

        # 创建中央窗口部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # 创建主布局
        main_layout = QHBoxLayout(central_widget)

        # 创建OpenGL窗口
        self.opengl_widget = OpenGLWidget()
        main_layout.addWidget(self.opengl_widget, 3)  # 3/4的空间给3D视图

        # 创建控制面板
        control_panel = self.create_control_panel()
        main_layout.addWidget(control_panel, 1)  # 1/4的空间给控制面板

        # 设置窗口样式
        self.setStyleSheet("""
            QMainWindow {
                background-color: #2c3e50;
            }
            QGroupBox {
                font: bold 12px;
                border: 2px solid #34495e;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            QLabel {
                color: white;
                font-size: 11px;
            }
            QDoubleSpinBox, QPushButton {
                padding: 5px;
                border-radius: 3px;
            }
        """)

    def create_control_panel(self):
        """创建控制面板"""
        panel = QWidget()
        panel.setMaximumWidth(300)
        layout = QVBoxLayout(panel)

        # 球体大小控制组
        size_group = QGroupBox("球体大小控制")
        size_layout = QVBoxLayout()

        # 半径控制
        radius_layout = QHBoxLayout()
        radius_label = QLabel("半径:")
        self.radius_spinbox = QDoubleSpinBox()
        self.radius_spinbox.setRange(0.1, 5.0)
        self.radius_spinbox.setSingleStep(0.1)
        self.radius_spinbox.setValue(1.0)
        self.radius_spinbox.valueChanged.connect(self.on_radius_changed)
        radius_layout.addWidget(radius_label)
        radius_layout.addWidget(self.radius_spinbox)
        size_layout.addLayout(radius_layout)

        size_group.setLayout(size_layout)
        layout.addWidget(size_group)

        # 球体位置控制组
        position_group = QGroupBox("球体位置控制")
        position_layout = QVBoxLayout()

        # X坐标控制
        x_layout = QHBoxLayout()
        x_label = QLabel("X坐标:")
        self.x_spinbox = QDoubleSpinBox()
        self.x_spinbox.setRange(-5.0, 5.0)
        self.x_spinbox.setSingleStep(0.1)
        self.x_spinbox.setValue(0.0)
        self.x_spinbox.valueChanged.connect(self.on_position_changed)
        x_layout.addWidget(x_label)
        x_layout.addWidget(self.x_spinbox)
        position_layout.addLayout(x_layout)

        # Y坐标控制
        y_layout = QHBoxLayout()
        y_label = QLabel("Y坐标:")
        self.y_spinbox = QDoubleSpinBox()
        self.y_spinbox.setRange(-5.0, 5.0)
        self.y_spinbox.setSingleStep(0.1)
        self.y_spinbox.setValue(0.0)
        self.y_spinbox.valueChanged.connect(self.on_position_changed)
        y_layout.addWidget(y_label)
        y_layout.addWidget(self.y_spinbox)
        position_layout.addLayout(y_layout)

        # Z坐标控制
        z_layout = QHBoxLayout()
        z_label = QLabel("Z坐标:")
        self.z_spinbox = QDoubleSpinBox()
        self.z_spinbox.setRange(-5.0, 5.0)
        self.z_spinbox.setSingleStep(0.1)
        self.z_spinbox.setValue(0.0)
        self.z_spinbox.valueChanged.connect(self.on_position_changed)
        z_layout.addWidget(z_label)
        z_layout.addWidget(self.z_spinbox)
        position_layout.addLayout(z_layout)

        position_group.setLayout(position_layout)
        layout.addWidget(position_group)

        # 颜色控制组
        color_group = QGroupBox("颜色控制")
        color_layout = QVBoxLayout()

        self.color_button = QPushButton("选择球体颜色")
        self.color_button.clicked.connect(self.on_color_changed)
        color_layout.addWidget(self.color_button)

        color_group.setLayout(color_layout)
        layout.addWidget(color_group)

        # 显示控制组
        display_group = QGroupBox("显示控制")
        display_layout = QVBoxLayout()

        self.grid_checkbox = QPushButton("隐藏网格")
        self.grid_checkbox.setCheckable(True)
        self.grid_checkbox.clicked.connect(self.on_grid_toggle)
        display_layout.addWidget(self.grid_checkbox)

        display_group.setLayout(display_layout)
        layout.addWidget(display_group)

        # 重置控制组
        reset_group = QGroupBox("重置")
        reset_layout = QVBoxLayout()

        self.reset_button = QPushButton("重置所有参数")
        self.reset_button.clicked.connect(self.on_reset)
        reset_layout.addWidget(self.reset_button)

        reset_group.setLayout(reset_layout)
        layout.addWidget(reset_group)

        # 添加弹性和滚动区域
        layout.addStretch()

        return panel

    def on_radius_changed(self, value):
        """半径改变时的回调"""
        self.opengl_widget.update_sphere_radius(value)

    def on_position_changed(self):
        """位置改变时的回调"""
        x = self.x_spinbox.value()
        y = self.y_spinbox.value()
        z = self.z_spinbox.value()
        self.opengl_widget.update_center_position(x, y, z)

    def on_color_changed(self):
        """颜色改变时的回调"""
        color = QColorDialog.getColor()
        if color.isValid():
            self.opengl_widget.update_sphere_color(color)
            # 改变按钮的样式显示当前颜色
            self.color_button.setStyleSheet(f"background-color: {color.name()};")

    def on_grid_toggle(self):
        """网格显示切换时的回调"""
        show = self.grid_checkbox.isChecked()
        if show:
            self.grid_checkbox.setText("显示网格")
            self.opengl_widget.toggle_grid(True)
        else:
            self.grid_checkbox.setText("隐藏网格")
            self.opengl_widget.toggle_grid(False)

    def on_reset(self):
        """重置所有参数"""
        # 重置UI控件
        self.radius_spinbox.setValue(1.0)
        self.x_spinbox.setValue(0.0)
        self.y_spinbox.setValue(0.0)
        self.z_spinbox.setValue(0.0)

        # 重置球体参数
        self.opengl_widget.update_sphere_radius(1.0)
        self.opengl_widget.update_center_position(0.0, 0.0, 0.0)

        # 重置相机视角
        self.opengl_widget.rotation_x = 30
        self.opengl_widget.rotation_y = 45
        self.opengl_widget.zoom = -5.0
        self.opengl_widget.update()

        # 重置颜色
        default_color = QColor(255, 0, 0)  # 红色
        self.opengl_widget.update_sphere_color(default_color)
        self.color_button.setStyleSheet("background-color: #ff0000;")
        self.color_button.setText("选择球体颜色")

        # 重置网格显示（默认显示）
        self.opengl_widget.show_grid = True
        self.grid_checkbox.setChecked(False)
        self.grid_checkbox.setText("隐藏网格")


def main():
    """主函数"""
    app = QApplication(sys.argv)

    # 创建并显示主窗口
    window = MainWindow()
    window.show()

    # 进入事件循环
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
