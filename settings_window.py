from PyQt6.QtWidgets import QPushButton, QVBoxLayout, QLabel, QWidget, QLineEdit
from PyQt6.QtCore import QSize, Qt

class SettingsWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Jeca | Settings")
        layout = QVBoxLayout()
        self.setLayout(layout)

        layout.addWidget(QLabel("### API Settings", textFormat=Qt.TextFormat.MarkdownText))
        layout.addWidget(QLabel("For Jeca to function, it is necessary to have an API key for AeroDataBox from RapidAPI."))
        layout.addWidget(QLabel("**Enter API Key:**", textFormat=Qt.TextFormat.MarkdownText))
        self.key_input = QLineEdit()
        layout.addWidget(self.key_input)

        save_button = QPushButton('Save API Key')
        save_button.setFixedSize(QSize(300,30))
        save_button.clicked.connect(self.save_key)
        layout.addWidget(save_button)

        back_button = QPushButton('Done')
        back_button.setFixedSize(QSize(300,30))
        back_button.clicked.connect(self.close_window)
        layout.addWidget(back_button, alignment=Qt.AlignmentFlag.AlignCenter)

    def save_key(self):
        key = self.key_input.text().strip()
        with open ('key.txt', 'w') as f:
            f.write(key)

    def close_window(self):
        self.hide()
        