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
        self.setGeometry(150, 150, 700, 420)

        self.csv_msg = QMessageBox(self)
        self.csv_msg.setIcon(QMessageBox.Icon.Information)
        self.csv_msg.setText("CSV file has been exported successfully.\nOpen file now?")
        self.csv_msg.setWindowTitle("CSV File")
        self.csv_msg.setStandardButtons(
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        self.csv_msg.buttonClicked.connect(self.csv_msg_button_clicked)

        self.body_select = QComboBox(self)
        self.body_select.setGeometry(540, 45, 150, 38)
        self.body_select.addItem("Body 1")
        self.body_select.addItem("Body 2")
        self.body_select.addItem("Both Bodies")

        self.draw_button = QPushButton("Draw", self)
        self.draw_button.setGeometry(540, 95, 150, 38)
        self.draw_button.clicked.connect(self.draw_graph)

        self.clear_button = QPushButton("Clear", self)
        self.clear_button.setGeometry(540, 145, 150, 38)
        self.clear_button.clicked.connect(self.clear_graph)

        self.export_csv_button = QPushButton("Export CSV", self)
        self.export_csv_button.setGeometry(540, 215, 150, 38)
        self.export_csv_button.clicked.connect(self.export_csv)

        self.graph = FigureCanvas(Figure(figsize=(5, 4)))
        self.graph.setParent(self)
        self.graph.setGeometry(25, 15, 495, 385)
        self.setup_graph()

    def setup_graph(self):
        self.graph.figure.clear()
        self.ax = self.graph.figure.add_subplot(111)
        self.ax.set_title("Temperature vs. Time")
        self.ax.set_xlabel("Time [s]")
        self.ax.set_ylabel("Temperature [°C]")
        self.ax.set_ylim(0, 205)
        self.ax.grid(True, linestyle="--", alpha=0.5)
        self.graph.figure.patch.set_facecolor((0.941, 0.941, 0.941))
        self.graph.draw()

    def draw_graph(self):
        if self.main_window is None:
            return

        times = self.main_window.time_history
        t1 = self.main_window.body1_temp_history
        t2 = self.main_window.body2_temp_history

        if not times:
            return

        choice = self.body_select.currentText()

        if choice == "Body 1":
            self.ax.plot(times, t1, label="Body 1", color="red", linewidth=2)
        elif choice == "Body 2":
            self.ax.plot(times, t2, label="Body 2", color="blue", linewidth=2)
        else:
            self.ax.plot(times, t1, label="Body 1", color="red", linewidth=2)
            self.ax.plot(times, t2, label="Body 2", color="blue", linewidth=2)

        self.ax.legend(loc="best")
        self.graph.draw()

    def clear_graph(self):
        self.setup_graph()

    def export_csv(self):
        if self.main_window is None:
            return

        times = self.main_window.time_history
        t1 = self.main_window.body1_temp_history
        t2 = self.main_window.body2_temp_history

        filename = "heat_exchange_data.csv"
        with open(filename, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(["זמן", "טמפרטורה 1", "טמפרטורה 2"])
            for i in range(len(times)):
                writer.writerow([times[i], t1[i], t2[i]])

        self.csv_msg.exec()

    def csv_msg_button_clicked(self, button):
        if self.csv_msg.standardButton(button) == QMessageBox.StandardButton.Yes:
            filepath = os.path.abspath("heat_exchange_data.csv")
            os.startfile(filepath)



if __name__ == "__main__":
    app = QApplication()
    window = GraphWindow(QWidget)
    window.show()
    app.exec()