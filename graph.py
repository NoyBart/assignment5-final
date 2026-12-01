import csv
import os
import sys

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QMessageBox,
    QPushButton,
    QWidget,
)


class GraphWindow(QWidget):
    def __init__(self, main_window = None):
        super().__init__()
        self.main_window = main_window
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Graph Window")
        self.setGeometry(150, 150, 700, 400)




if __name__ == "__main__":
    app = QApplication()
    window = GraphWindow(QWidget)
    window.show()
    app.exec()