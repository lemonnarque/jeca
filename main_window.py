from PyQt6.QtWidgets import QMainWindow, QPushButton
from PyQt6.QtCore import QSize

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Jeca")
        self.setFixedSize(QSize(400, 300))

        button = QPushButton("Create Google Calendar Link")
        button.setFixedSize(QSize(300, 30))
        button.clicked.connect(self.create_link)
        self.setCentralWidget(button)

    def create_link(self):
        print('link:')
