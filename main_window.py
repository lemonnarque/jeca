from PyQt6.QtWidgets import QMainWindow, QPushButton, QVBoxLayout, QLabel, QWidget, QLineEdit, QDateEdit
from PyQt6.QtCore import QSize, QDate

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Jeca")

        central_widget = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Flight number"))

        self.flight_number_input = QLineEdit()
        layout.addWidget(self.flight_number_input)

        layout.addWidget(QLabel("Date (dd.MM.YYYY.)"))

        self.date_input = QDateEdit()
        self.date_input.setDate(QDate.currentDate())
        layout.addWidget(self.date_input)

        button = QPushButton("Create Google Calendar Link")
        button.setFixedSize(QSize(300, 30))
        layout.addWidget(button)

        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)
