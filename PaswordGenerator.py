from PyQt5.QtWidgets import ( QMainWindow, QApplication, QPushButton, QLabel, QCheckBox, QSpinBox, QMessageBox, QLineEdit)
from PyQt5 import uic
import sys
import string
import random

class UI(QMainWindow):
    def __init__(self):
        super(UI, self).__init__()

        # Load the ui file
        uic.loadUi("PasswordGenerator.ui", self)
        self.setWindowTitle("Password Generator")

        # Define our widgets
        self.txtPassword    = self.findChild(QLineEdit,   "txtPassword")
        self.spinBox        = self.findChild(QSpinBox,    "spinBox")
        self.checkUpper     = self.findChild(QCheckBox,   "checkUpper")
        self.checkLower     = self.findChild(QCheckBox,   "checkLower")
        self.checkNumbers   = self.findChild(QCheckBox,   "checkNumbers")
        self.checkSymbols   = self.findChild(QCheckBox,   "checkSymbols")
        self.btnGenerate    = self.findChild(QPushButton, "btnGenerate")
        self.btnCopy        = self.findChild(QPushButton, "btnCopy")
        self.labelLength    = self.findChild(QLabel,      "labelLength")

        # Connect Buttons
        self.btnGenerate.clicked.connect(self.generate_password)
        self.btnCopy.clicked.connect(self.copy_password)

        # Show The App
        self.show()

    def generate_password(self):
        # Step 1: Read settings from UI
        length  = self.spinBox.value()
        upper   = self.checkUpper.isChecked()
        lower   = self.checkLower.isChecked()
        numbers = self.checkNumbers.isChecked()
        symbols = self.checkSymbols.isChecked()

        # Step 2: Build character set
        chars = ""
        if upper:   chars += string.ascii_uppercase
        if lower:   chars += string.ascii_lowercase
        if numbers: chars += string.digits
        if symbols: chars += string.punctuation

        # Step 3: Check if no option is selected
        if not chars:
            QMessageBox.about(self, "Error", "Please select at least one option!")
            return

        # Step 4: If length is zero or too low
        if length < 1:
            QMessageBox.about(self, "Error", "Password length must be at least 1!")
            return

        # Step 5: Generate password
        password = "".join(random.choice(chars) for _ in range(length))

        # Step 6: Display password in txtPassword
        self.txtPassword.setText(password)

     
    def copy_password(self):
        password = self.txtPassword.text()

        if not password:
            QMessageBox.about(self, "Error", "Generate a password first!")
            return

        # Copy to clipboard using built-in Qt
        clipboard = QApplication.clipboard()
        clipboard.setText(password)

        # Display success message in titlebar
        self.setWindowTitle("Password Generator — Copied!")


# Initialize The App
app = QApplication(sys.argv)
UIWindow = UI()
app.exec_()

