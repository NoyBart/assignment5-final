from PySide6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QComboBox
from Body import Body

class HeatTransfer(QWidget):

    def __init__(self):
        super().__init__()



if __name__ == '__main__':
    app = QApplication()
    window = HeatTransfer()
    window.show()
    app.exec()