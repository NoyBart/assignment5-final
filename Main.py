from PySide6.QtWidgets import QApplication, QFrame, QHBoxLayout, QVBoxLayout, QWidget
from PySide6.QtCore import Qt
from Body import Body
from about import AboutWindow

class HeatTransfer(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heat Transfer")        
        self.setMinimumSize(700, 500)

        self.main_layout = QVBoxLayout(self)

        self.boxes_row = QHBoxLayout()
        self.left_box = self._make_box("rgb(0, 0, 0)")
        self.right_box = self._make_box("rgb(255, 0, 0)")
        self.connector = QFrame()
        self.connector.setFixedSize(80, 16)
        self.connector.setStyleSheet("background-color: rgb(160, 160, 160);")

        self.boxes_row.addWidget(self.left_box)
        self.boxes_row.addWidget(
            self.connector, alignment=Qt.AlignmentFlag.AlignVCenter)
        self.boxes_row.addWidget(self.right_box)
        self.boxes_row.addStretch(0)

        self.main_layout.addLayout(self.boxes_row)
        self.main_layout.addStretch(1)

    @staticmethod
    def _make_box(rgb_color):
        box = QFrame()
        box.setFixedSize(140, 200)
        box.setStyleSheet(f"background-color: {rgb_color}; border-radius: 18px;")
        return box


    def show_about_window(self):
        self.about_window = AboutWindow()
        self.about_window.show()


if __name__ == '__main__':
    app = QApplication()
    window = HeatTransfer()
    window.show()
    app.exec()