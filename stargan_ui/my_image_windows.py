from PyQt5 import QtCore
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QMainWindow
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtWidgets import *

from my_windows import Ui_Dialog


class ImageGenThread(QtCore.QThread):
    signal = QtCore.pyqtSignal(list, list)

    def __init__(self, img_path, parent=None):
        super(ImageGenThread, self).__init__(parent)
        self.image_raw = "./test.ico"
        self.image_gen = "./test.ico"
        self.img_path = img_path

    def run(self):
        from main_my_v2 import do_infer_v2

        result_path, x_fake_path_list, selected_attrs = do_infer_v2(self.img_path, )

        print("emit ImageGenThread")
        self.signal.emit(x_fake_path_list, selected_attrs)


class ImageWindow(QMainWindow, Ui_Dialog):
    def __init__(self, parent=None):
        super(ImageWindow, self).__init__(parent)
        self.setupUi(self)
        self.setFixedSize(742, 363)
        self.setWindowTitle("Image generation system")

        self.image_gen = list()
        self.attr_names = list()
        self.current_index = 0

        self.ori_img_path = ''

        self.lb_ori_image.setAlignment(Qt.AlignCenter)
        self.lb_gen_image.setAlignment(Qt.AlignCenter)
        self.bt_pick_image.clicked.connect(self.select_single_file)

        self.bt_do_gen.clicked.connect(self.on_button_click)
        self.image_gen_thread = None

        self.bt_up_image.clicked.connect(self.show_prev_image)
        self.bt_down_image.clicked.connect(self.show_next_image)

        self.show()

    def _clear_image(self):
        self.lb_gen_image.clear()

    def select_single_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "选择文件", "", "All Files (*)")
        if file_path:
            print(file_path)
        pixmap = QPixmap(file_path)

        self.ori_img_path = file_path
        self.lb_ori_image.setPixmap(pixmap.scaled(self.lb_ori_image.size(), aspectRatioMode=True))

    def on_button_click(self):
        self._clear_image()
        self.lb_gen_image.setText("Processing...")
        self.image_gen_thread = ImageGenThread(img_path=self.ori_img_path)
        self.image_gen_thread.signal.connect(self.do_image_gen)

        if not self.image_gen_thread.isRunning():
            self.image_gen_thread.start()

    def do_image_gen(self, image_gen, attr_names):

        self.image_gen = image_gen
        self.attr_names = attr_names
        self.current_index = 0
        self.load_image(self.current_index)
        self.lb_attr_name.setText(self.attr_names[self.current_index])

    def load_image(self, index):
        if 0 <= index < len(self.image_gen):
            self.current_index = index
            pixmap = QPixmap(self.image_gen[self.current_index])
            self.lb_gen_image.setPixmap(pixmap.scaled(self.lb_gen_image.size(), aspectRatioMode=True))
            self.lb_attr_name.setText(self.attr_names[self.current_index])

    def show_prev_image(self):
        if self.current_index > 0:
            self.current_index -= 1
            self.load_image(self.current_index)

    def show_next_image(self):
        if self.current_index < len(self.image_gen) - 1:
            self.current_index += 1
            self.load_image(self.current_index)

    def stop_threads(self):
        self.image_gen_thread.quit()
        self.image_gen_thread.wait()
