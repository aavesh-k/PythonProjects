import sys
import pytz
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout,
    QPushButton, QComboBox, QLineEdit, QMessageBox
)
from PyQt5.QtCore import QTimer, QTime, QDate, Qt
from PyQt5.QtGui import QFont


class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.timer = QTimer(self)
        self.alarm_time = None
        self.use_24_hour = False
        self.dark_mode = True
        self.selected_timezone = pytz.timezone('Asia/Kolkata')

        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Digital Clock")
        self.setGeometry(200, 100, 800, 300)

        # Widgets
        self.time_label = QLabel()
        self.date_label = QLabel()
        self.alarm_input = QLineEdit()
        self.alarm_button = QPushButton("Set Alarm")
        self.timezone_box = QComboBox()
        self.toggle_format_button = QPushButton("Toggle 12/24 Hour")
        self.toggle_theme_button = QPushButton("Toggle Theme")

        # Timezone list
        self.timezone_box.addItems(pytz.all_timezones)
        self.timezone_box.setCurrentText("Asia/Kolkata")

        # Layouts
        vbox = QVBoxLayout()
        hbox = QHBoxLayout()

        self.time_label.setAlignment(Qt.AlignCenter)
        self.date_label.setAlignment(Qt.AlignCenter)
        self.time_label.setFont(QFont("Arial", 60))
        self.date_label.setFont(QFont("Arial", 20))

        vbox.addWidget(self.time_label)
        vbox.addWidget(self.date_label)

        hbox.addWidget(QLabel("Timezone:"))
        hbox.addWidget(self.timezone_box)
        hbox.addWidget(QLabel("Alarm (HH:MM):"))
        hbox.addWidget(self.alarm_input)
        hbox.addWidget(self.alarm_button)
        hbox.addWidget(self.toggle_format_button)
        hbox.addWidget(self.toggle_theme_button)

        vbox.addLayout(hbox)
        self.setLayout(vbox)

        # Connect signals
        self.timer.timeout.connect(self.update_time)
        self.alarm_button.clicked.connect(self.set_alarm)
        self.toggle_format_button.clicked.connect(self.toggle_time_format)
        self.toggle_theme_button.clicked.connect(self.toggle_theme)
        self.timezone_box.currentTextChanged.connect(self.change_timezone)

        self.apply_theme()

        self.timer.start(1000)
        self.update_time()

    def update_time(self):
        tz = self.selected_timezone
        now = QTime.currentTime()
        qdate = QDate.currentDate()

        from datetime import datetime
        local_time = datetime.now(tz)
        if self.use_24_hour:
            time_str = local_time.strftime("%H:%M:%S")
        else:
            time_str = local_time.strftime("%I:%M:%S %p")

        date_str = local_time.strftime("%A, %B %d, %Y")

        self.time_label.setText(time_str)
        self.date_label.setText(date_str)

        # Check alarm
        if self.alarm_time and local_time.strftime("%H:%M") == self.alarm_time:
            self.show_alarm()

    def set_alarm(self):
        time_str = self.alarm_input.text()
        if time_str:
            self.alarm_time = time_str
            QMessageBox.information(self, "Alarm Set", f"Alarm set for {time_str}")
        else:
            QMessageBox.warning(self, "Error", "Enter alarm time in HH:MM format")

    def show_alarm(self):
        self.alarm_time = None
        QMessageBox.information(self, "Alarm", "⏰ Alarm Time Reached!")

    def toggle_time_format(self):
        self.use_24_hour = not self.use_24_hour
        self.update_time()

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        self.apply_theme()

    def apply_theme(self):
        if self.dark_mode:
            self.setStyleSheet("background-color: black; color: white;")
            self.time_label.setStyleSheet("color: white;")
            self.date_label.setStyleSheet("color: white;")
        else:
            self.setStyleSheet("background-color: white; color: black;")
            self.time_label.setStyleSheet("color: black;")
            self.date_label.setStyleSheet("color: black;")

    def change_timezone(self, tz_name):
        try:
            self.selected_timezone = pytz.timezone(tz_name)
        except Exception:
            self.selected_timezone = pytz.utc


if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())
