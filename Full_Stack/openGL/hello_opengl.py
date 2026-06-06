from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtOpenGLWidgets import QOpenGLWidget
from OpenGL.GL import *
from OpenGL.GLU import gluPerspective
import sys


# 自定义 OpenGL 窗口，继承自 QOpenGLWidget
class HelloOpenGLWidget(QOpenGLWidget):
    def __init__(self):
        super().__init__()
        # 初始化旋转角度（用于动画）
        self.angle = 0

    def initializeGL(self):
        """
        初始化 OpenGL 资源，只在程序启动时执行一次
        """
        # 设置清空颜色为黑色 (R,G,B,A)
        glClearColor(0.0, 0.0, 0.0, 1.0)
        # 启用深度测试，确保远处的面被近处的面遮挡，实现正确的 3D 效果
        glEnable(GL_DEPTH_TEST)
        # 设置深度测试的比较函数：默认 GL_LESS，即深度值较小的（更近的）通过
        glDepthFunc(GL_LESS)

    def resizeGL(self, w, h):
        """
        当窗口大小改变时调用
        :param w: 新的窗口宽度（像素）
        :param h: 新的窗口高度（像素）
        """
        # 防止高度为 0 导致除法错误
        if h == 0:
            h = 1
        # 设置视口（绘制区域）为整个窗口
        glViewport(0, 0, w, h)
        # 切换到投影矩阵模式（操作投影矩阵）
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()  # 重置投影矩阵为单位矩阵
        # 设置透视投影：视角45度，宽高比，近平面0.1，远平面100.0
        gluPerspective(45.0, w / h, 0.1, 100.0)
        # 切换回模型视图矩阵模式（操作物体变换矩阵）
        glMatrixMode(GL_MODELVIEW)

    def paintGL(self):
        """
        每一帧绘制时调用，用来渲染 3D 场景
        """
        # 清除颜色缓冲区和深度缓冲区（基于之前设置的颜色和深度值）
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        # 重置模型视图矩阵（清除之前的平移/旋转/缩放）
        glLoadIdentity()
        # 将相机向后移动 5 个单位（此时相机在 Z 轴正方向 5 的位置，看向原点）
        glTranslatef(0.0, 0.0, -5.0)
        # 绕 Y 轴旋转当前角度（实现旋转动画）
        glRotatef(self.angle, 0.0, 1.0, 0.0)
        # 绕 X 轴轻微倾斜，让立体感更强
        glRotatef(20.0, 1.0, 0.0, 0.0)

        # ----- 开始绘制立方体（六个面，每个面用四边形）-----
        # 为便于理解，每个面使用不同的颜色，并手动定义顶点坐标
        # 正方体的边长 = 2（范围 -1 到 1 之间）

        # 1. 前面（红色）
        glColor3f(1.0, 0.0, 0.0)  # 设置当前颜色为红色
        glBegin(GL_QUADS)  # 开始绘制四边形
        glVertex3f(-1.0, -1.0, 1.0)  # 左下
        glVertex3f(1.0, -1.0, 1.0)  # 右下
        glVertex3f(1.0, 1.0, 1.0)  # 右上
        glVertex3f(-1.0, 1.0, 1.0)  # 左上
        glEnd()

        # 2. 后面（绿色）
        glColor3f(0.0, 1.0, 0.0)
        glBegin(GL_QUADS)
        glVertex3f(-1.0, -1.0, -1.0)
        glVertex3f(-1.0, 1.0, -1.0)
        glVertex3f(1.0, 1.0, -1.0)
        glVertex3f(1.0, -1.0, -1.0)
        glEnd()

        # 3. 左面（蓝色）
        glColor3f(0.0, 0.0, 1.0)
        glBegin(GL_QUADS)
        glVertex3f(-1.0, -1.0, -1.0)
        glVertex3f(-1.0, -1.0, 1.0)
        glVertex3f(-1.0, 1.0, 1.0)
        glVertex3f(-1.0, 1.0, -1.0)
        glEnd()

        # 4. 右面（黄色）
        glColor3f(1.0, 1.0, 0.0)
        glBegin(GL_QUADS)
        glVertex3f(1.0, -1.0, -1.0)
        glVertex3f(1.0, 1.0, -1.0)
        glVertex3f(1.0, 1.0, 1.0)
        glVertex3f(1.0, -1.0, 1.0)
        glEnd()

        # 5. 上面（青色）
        glColor3f(0.0, 1.0, 1.0)
        glBegin(GL_QUADS)
        glVertex3f(-1.0, 1.0, -1.0)
        glVertex3f(-1.0, 1.0, 1.0)
        glVertex3f(1.0, 1.0, 1.0)
        glVertex3f(1.0, 1.0, -1.0)
        glEnd()

        # 6. 下面（紫色）
        glColor3f(1.0, 0.0, 1.0)
        glBegin(GL_QUADS)
        glVertex3f(-1.0, -1.0, -1.0)
        glVertex3f(1.0, -1.0, -1.0)
        glVertex3f(1.0, -1.0, 1.0)
        glVertex3f(-1.0, -1.0, 1.0)
        glEnd()
        # ----- 绘制结束 -----

        # 更新旋转角度：每帧增加 1 度（实现自动旋转）
        self.angle += 1.0
        # 如果角度超过 360 度，减去 360（可选，防止过大）
        if self.angle >= 360.0:
            self.angle -= 360.0

        # 强制更新窗口（自动调用 paintGL），形成动画效果
        self.update()


# 主窗口，只包含一个 OpenGL 控件
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        # 设置窗口标题
        self.setWindowTitle("OpenGL 正方体演示")
        # 设置窗口初始大小（宽度，高度）
        self.setGeometry(100, 100, 800, 600)
        # 创建一个 OpenGL 控件作为中央控件（窗口内唯一的内容）
        self.gl_widget = HelloOpenGLWidget()
        self.setCentralWidget(self.gl_widget)


# 程序入口
if __name__ == "__main__":
    # 创建 QApplication 实例
    app = QApplication(sys.argv)
    # 创建主窗口
    window = MainWindow()
    # 显示窗口
    window.show()
    # 进入事件循环，程序结束则返回退出码
    sys.exit(app.exec())
