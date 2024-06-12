
import sys
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication,
    QGridLayout,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QLabel,
    QWidget,
    QMessageBox
)

#______________________________

app = QApplication(sys.argv)

layout = QVBoxLayout()

window = QWidget()
window.setWindowTitle("Number Base Converter")
window.setGeometry(5000, 5000, 300, 200)

#___

label_1_title = QLabel('Hex to Dec')
layout.addWidget(label_1_title)

label_1 = QLabel('Enter the Hex number (e.g: 0x12FA):')
layout.addWidget(label_1)

text_box_1 = QLineEdit()
layout.addWidget(text_box_1)

#___

def button_click():
    try:
        # Retrieve the text from the text box
        text_1 = text_box_1.text()

        # Convert the text to an hex
        n_hex0 = int(text_1, 16)
        n_hex = hex(n_hex0)

        # Perform a calculation
        n_dec = int(n_hex, 16)


        # Display the result in a message box
        QMessageBox.information(window, 'Result:', f' {n_dec}')

    except ValueError:
        # Handle the case where the text is not a valid integer
        QMessageBox.warning(window, 'Input Error', 'Please enter a valid number.')


button = QPushButton('Calculate')
button.clicked.connect(button_click)
layout.addWidget(button)



window.setLayout(layout)




# 4. Show your application's GUI
window.show()

# 5. Run your application's event loop
sys.exit(app.exec())



"""
# Number base converter

# Hex to Dec

n_hex = input("Enter the Hex number: ")

def Hex2Dec(n_hex):

    n_dec = int(n_hex, 16)

    return n_dec


convertion = Hex2Dec(n_hex)


print(f"The decimal number is: {convertion}")
"""