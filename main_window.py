from PyQt6.QtWidgets import QMainWindow, QPushButton, QVBoxLayout, QLabel, QWidget, QLineEdit, QDateEdit
from PyQt6.QtCore import QSize, QDate
import webbrowser
from flight import Flight
from event import CalendarEvent

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Jeca")

        central_widget = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Flight number"))

        self.flight_number_input = QLineEdit()
        layout.addWidget(self.flight_number_input)

        layout.addWidget(QLabel("Date"))

        self.date_input = QDateEdit()
        self.date_input.setDate(QDate.currentDate())
        layout.addWidget(self.date_input)

        button = QPushButton("Create Google Calendar Link")
        button.setFixedSize(QSize(300, 30))
        button.clicked.connect(self.create_flight)
        layout.addWidget(button)

        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    def create_flight(self):
        flight_number = self.flight_number_input.text().strip()
        date = self.date_input.date().toString('yyyy-MM-dd')
        flight = Flight(flight_number=flight_number, date=date)
        event = CalendarEvent()
        link = event.flight_to_event(flight)
        webbrowser.open(link)
