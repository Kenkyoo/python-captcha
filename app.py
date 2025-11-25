import random
import string
import sys

from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from PySide6.QtCore import Qt

c = string.digits + string.ascii_letters
x = ''.join(random.choices(c, k=5))

app = QApplication(sys.argv)

window = QWidget()
window.resize(400, 400)
layout = QVBoxLayout()

input_string = QLineEdit()
input_string.setPlaceholderText("Type here the code...")

title = QLabel("Complete the catpcha")
code = QLabel(x)
label = QLabel("...")
btn = QPushButton("Set")
btn2 = QPushButton("Volver a generar")

label.setAlignment(Qt.AlignCenter)
code.setAlignment(Qt.AlignCenter)
title.setAlignment(Qt.AlignCenter)
input_string.setAlignment(Qt.AlignCenter)

def random_code():
    global x
    x = ''.join(random.choices(c, k=5))
    code.setText(x)
    label.setText("...")   # limpia el resultado

def generate_code():
    a = input_string.text()

    if a == x:
        label.setText("Correct")
    else:
        label.setText("Wrong!, try again")


btn.clicked.connect(generate_code)
btn2.clicked.connect(random_code)
layout.addWidget(title)
layout.addWidget(code)
layout.addWidget(input_string)
layout.addWidget(btn)
layout.addWidget(btn2)
layout.addWidget(label)
window.setLayout(layout)
window.show()

app.exec()
