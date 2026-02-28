import sys
from image_window import ImageWindow
from PyQt5.QtWidgets import QApplication


if __name__ == '__main__':
    app = QApplication(sys.argv)
    mainWindow = ImageWindow()
    app.aboutToQuit.connect(mainWindow.stop_threads)
    sys.exit(app.exec_())
