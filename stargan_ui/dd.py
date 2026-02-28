import sys
from PyQt5.QtWidgets import QApplication, QLabel, QMainWindow, QVBoxLayout, QWidget, QPushButton, QHBoxLayout
from PyQt5.QtGui import QPixmap
from PyQt5 import QtCore, QtGui, QtWidgets


class ImageViewer(QMainWindow):
    def __init__(self, image_paths):
        super().__init__()

        # 设置窗口标题
        self.setWindowTitle("Image Viewer")

        # 图片路径列表
        self.image_paths = image_paths
        self.current_index = 0  # 当前显示的图片索引

        # 创建一个 QLabel 用于显示图片
        self.image_label = QLabel(self)
        self.image_label.setAlignment(QtCore.Qt.AlignCenter)  # 图片居中显示

        # 加载并显示第一张图片
        # self.load_image(self.current_index)

        # 创建“上一张”和“下一张”按钮
        self.prev_button = QPushButton("上一张", self)
        self.next_button = QPushButton("下一张", self)

        # 连接按钮的点击事件
        self.prev_button.clicked.connect(self.show_prev_image)
        self.next_button.clicked.connect(self.show_next_image)

        # 创建一个水平布局放置按钮
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.prev_button)
        button_layout.addWidget(self.next_button)

        # 创建一个垂直布局放置 QLabel 和按钮
        main_layout = QVBoxLayout()
        main_layout.addWidget(self.image_label)
        main_layout.addLayout(button_layout)

        # 创建一个 QWidget 作为主窗口的中心部件
        central_widget = QWidget(self)
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

    def load_image(self, index):
        """加载并显示指定索引的图片"""
        if 0 <= index < len(self.image_paths):
            self.current_index = index
            pixmap = QPixmap(self.image_paths[self.current_index])
            # self.image_label.setPixmap(pixmap.scaled(self.image_label.size(), QtCore.Qt.KeepAspectRatio))
            self.image_label.setPixmap(pixmap)

        else:
            print("索引超出范围")

    def show_prev_image(self):
        """显示上一张图片"""
        if self.current_index > 0:
            self.current_index -= 1
            self.load_image(self.current_index)

    def show_next_image(self):
        """显示下一张图片"""
        if self.current_index < len(self.image_paths) - 1:
            self.current_index += 1
            self.load_image(self.current_index)

    def resizeEvent(self, event):
        """窗口大小变化时，调整图片大小"""
        self.load_image(self.current_index)
        super().resizeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # 图片路径列表
    image_paths = [
        r"D:\BaiduNetdiskDownload\celeba\images_demo\000007.jpg",
        "stargan_celeba_128/results/000007_Black_Hair.jpg",
        "stargan_celeba_128/results/000007_Blond_Hair.jpg",
        "stargan_celeba_128/results/000007_Brown_Hair.jpg",
        "stargan_celeba_128/results/000007_Male.jpg",
        "stargan_celeba_128/results/000007_Young.jpg"
        # 添加更多图片路径
    ]

    # 创建并显示主窗口
    viewer = ImageViewer(image_paths)
    viewer.resize(800, 600)
    viewer.show()

    sys.exit(app.exec_())
