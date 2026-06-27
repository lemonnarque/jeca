from PyQt6.QtWidgets import QMainWindow, QPushButton, QVBoxLayout, QLabel, QWidget, QLineEdit, QDateEdit
from PyQt6.QtCore import QSize, QDate, Qt
import webbrowser
from pathlib import Path

from flight import Flight
from event import GoogleCalendarEvent, IcsCalendarEvent
from settings_window import SettingsWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.w = None

        self.setWindowTitle("Jeca")

        central_widget = QWidget()
        layout = QVBoxLayout()

        settings_button = QPushButton('⚙')
        settings_button.setFixedSize(QSize(30,30))
        settings_button.clicked.connect(self.show_settings_window)
        layout.addWidget(settings_button)

        layout.addWidget(QLabel("**Flight number:**", textFormat=Qt.TextFormat.MarkdownText))

        self.flight_number_input = QLineEdit()
        layout.addWidget(self.flight_number_input)

        layout.addWidget(QLabel("**Date:**", textFormat=Qt.TextFormat.MarkdownText))

        self.date_input = QDateEdit()
        self.date_input.setDate(QDate.currentDate())
        layout.addWidget(self.date_input)

        google_button = QPushButton("Create Google Calendar Link")
        google_button.setFixedSize(QSize(300, 30))
        google_button.clicked.connect(self.create_google_calendar_link)
        layout.addWidget(google_button)

        ics_button = QPushButton("Create .ics File")
        ics_button.setFixedSize(QSize(300, 30))
        ics_button.clicked.connect(self.create_ics_file)
        layout.addWidget(ics_button)

        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    def show_settings_window(self):
        if self.w is None:
            self.w = SettingsWindow()
        self.w.show()

    def _build_flight(self):
        flight_number = self.flight_number_input.text().strip()
        date = self.date_input.date().toString('yyyy-MM-dd')
        return Flight(flight_number=flight_number, date=date)

    def _open_output(self, output: str | Path):
        if isinstance(output, Path):
            webbrowser.open(output.resolve().as_uri())
            return

        webbrowser.open(output)

    def create_google_calendar_link(self):
        flight = self._build_flight()
        output = GoogleCalendarEvent().flight_to_event(flight)
        self._open_output(output)

    def create_ics_file(self):
        flight = self._build_flight()
        output = IcsCalendarEvent().flight_to_event(flight)
        self._open_output(output)
