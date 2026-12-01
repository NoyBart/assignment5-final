from PySide6.QtWidgets import (
    QAbstractSpinBox,
    QApplication,
    QDoubleSpinBox,
    QLabel,
    QPushButton,
    QSlider,
    QWidget,
)
from PySide6.QtCore import Qt, QTimer
from Body import Body
from about import AboutWindow
from graph import GraphWindow

class HeatTransfer(QWidget,QTimer,Qt):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heat Transfer")        
        self.setMinimumSize(700, 500)
        self.setGeometry(100, 100, 760, 500)

        self.body1 = None
        self.body2 = None
        self.dt = 0.1

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.sim_time = 0.0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []
        self.graph_window = None
     
        self.setupUI()

    def setupUI(self):
        #סליידר חיצוני שמאלי
        self.slider_left = QSlider(Qt.Orientation.Vertical, self)
        self.slider_left.setGeometry(70, 40, 25, 160)
        self.slider_left.setRange(0, 200)
        self.slider_left.setValue(200)
        self.slider_left.valueChanged.connect(self.left_slider_method)

        #קובייה שמאלית (x=120, width=150 -> מסתיימת ב-x=270)
        self.box_left = QLabel(self)
        self.box_left.setGeometry(120, 20, 150, 200)
        self.box_left.setStyleSheet("background-color: rgb(255, 0, 0); border-radius: 18px;")

        #מלבן מחבר אפור צמוד לקוביות (x=270, width=220 -> מסתיים ב-x=490)
        self.connector = QLabel(self)
        self.connector.setGeometry(270, 110, 220, 20)
        self.connector.setStyleSheet("background-color: darkgray;")

        #קובייה ימנית (x=490, width=150 -> מסתיימת ב-x=640)
        self.box_right = QLabel(self)
        self.box_right.setGeometry(490, 20, 150, 200)
        self.box_right.setStyleSheet("background-color: rgb(0, 0, 0); border-radius: 18px;")

        #סליידר חיצוני ימני
        self.slider_right = QSlider(Qt.Orientation.Vertical, self)
        self.slider_right.setGeometry(665, 40, 25, 160)
        self.slider_right.setRange(0, 200)
        self.slider_right.setValue(0)
        self.slider_right.valueChanged.connect(self.right_slider_method)

        #פרמטרים שמאליים
        self.temp_left_lbl = QLabel("Temp.:", self)
        self.temp_left_lbl.setGeometry(80, 230, 70, 25)
        self.temp_left = QDoubleSpinBox(self)
        self.temp_left.setGeometry(150, 230, 110, 25)
        self.temp_left.setRange(0, 1000)
        self.temp_left.setValue(200.0)
        self.temp_left.setSuffix(" °C")
        self.temp_left.setReadOnly(True)
        self.temp_left.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.temp_left.setStyleSheet("QDoubleSpinBox { background-color: lightgray; }")

        self.mass_left_lbl = QLabel("Mass:", self)
        self.mass_left_lbl.setGeometry(80, 265, 70, 25)
        self.mass_left = QDoubleSpinBox(self)
        self.mass_left.setGeometry(150, 265, 110, 25)
        self.mass_left.setRange(0.1, 10000)
        self.mass_left.setSuffix(" kg")
        self.mass_left.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)

        self.hcap_left_lbl = QLabel("H. Cap.:", self)
        self.hcap_left_lbl.setGeometry(80, 300, 70, 25)
        self.hcap_left = QDoubleSpinBox(self)
        self.hcap_left.setGeometry(150, 300, 110, 25)
        self.hcap_left.setRange(0.01, 100)
        self.hcap_left.setValue(0.10)
        self.hcap_left.setSuffix(" J/kg°C")
        self.hcap_left.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)

        #אמצע: מוליכות וכפתורים
        self.cond_lbl = QLabel("Conductivity", self)
        self.cond_lbl.setGeometry(315, 140, 130, 22)
        self.cond_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.conductivity = QDoubleSpinBox(self)
        self.conductivity.setGeometry(315, 165, 130, 28)
        self.conductivity.setRange(0.0, 100.0)
        self.conductivity.setValue(1.00)
        self.conductivity.setSuffix(" J/s°C")
        self.conductivity.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)

        self.start_btn = QPushButton("Start", self)
        self.start_btn.setGeometry(320, 320, 120, 35)
        self.start_btn.setCheckable(True)
        self.start_btn.toggled.connect(self.start_button_method)

        self.graphs_btn = QPushButton("Graphs", self)
        self.graphs_btn.setGeometry(320, 360, 120, 35)
        self.graphs_btn.clicked.connect(self.show_graph_window)

        self.about_btn = QPushButton("About", self)
        self.about_btn.setGeometry(320, 400, 120, 35)
        self.about_btn.clicked.connect(self.show_about_window)

        #פרמטרים ימניים
        self.temp_right_lbl = QLabel("Temp.:", self)
        self.temp_right_lbl.setGeometry(500, 230, 70, 25)
        self.temp_right = QDoubleSpinBox(self)
        self.temp_right.setGeometry(570, 230, 110, 25)
        self.temp_right.setRange(0, 1000)
        self.temp_right.setValue(0.0)
        self.temp_right.setSuffix(" °C")
        self.temp_right.setReadOnly(True)
        self.temp_right.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.temp_right.setStyleSheet("QDoubleSpinBox { background-color: lightgray; }")

        self.mass_right_lbl = QLabel("Mass:", self)
        self.mass_right_lbl.setGeometry(500, 265, 70, 25)
        self.mass_right = QDoubleSpinBox(self)
        self.mass_right.setGeometry(570, 265, 110, 25)
        self.mass_right.setRange(0.1, 10000)
        self.mass_right.setSuffix(" kg")
        self.mass_right.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        

        self.hcap_right_lbl = QLabel("H. Cap.:", self)
        self.hcap_right_lbl.setGeometry(500, 300, 70, 25)
        self.hcap_right = QDoubleSpinBox(self)
        self.hcap_right.setGeometry(570, 300, 110, 25)
        self.hcap_right.setRange(0.01, 100)
        self.hcap_right.setValue(0.10)
        self.hcap_right.setSuffix(" J/kg°C")
        self.hcap_right.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        

    def left_slider_method(self, value: int) -> None:
        value = self.slider_left.value()
        red = int(round((value / 200) * 255))
        self.temp_left.setValue(float(value))
        self.box_left.setStyleSheet(f'background-color: rgb({red},0,0)')
        

    def right_slider_method(self, value: int) -> None:
        value = self.slider_right.value()
        red = int(round((value / 200) * 255))
        self.temp_right.setValue(float(value))
        self.box_right.setStyleSheet(f'background-color: rgb({red},0,0)')

    def start_button_method(self, started: bool) -> None:
        checked = self.start_btn.isChecked()
        self.start_btn.setText("Stop" if started else "Start")
        if checked:
            self.body1 = Body(
                self.mass_left.value(),
                self.hcap_left.value(),
                self.temp_left.value(),
            )
            self.body2 = Body(
                self.mass_right.value(),
                self.hcap_right.value(),
                self.temp_right.value(),
            )
            self.timer.start(10)
        else:
            self.timer.stop()

    def timer_method(self):
        if self.body1 is None or self.body2 is None:
            return

        k = self.conductivity.value()
        q = k * (self.body1.temp - self.body2.temp) * self.dt

        new_t1 = self.body1.add_heat(-q)
        new_t2 = self.body2.add_heat(q)

        self.temp_left.setValue(new_t1)
        self.temp_right.setValue(new_t2)

        self.box_left.setStyleSheet(self.temp_to_style(new_t1))
        self.box_right.setStyleSheet(self.temp_to_style(new_t2))

        self.slider_left.blockSignals(True)
        self.slider_right.blockSignals(True)
        self.slider_left.setValue(int(round(new_t1)))
        self.slider_right.setValue(int(round(new_t2)))
        self.slider_left.blockSignals(False)
        self.slider_right.blockSignals(False)

    def show_graph_window(self):
        self.graph_window = GraphWindow(self)
        self.graph_window.show()

    def show_about_window(self):
        self.about_window = AboutWindow()
        self.about_window.show()


if __name__ == '__main__':
    app = QApplication()
    window = HeatTransfer()
    window.show()
    app.exec()