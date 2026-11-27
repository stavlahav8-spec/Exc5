import csv
import os

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PySide6.QtWidgets import QComboBox, QHBoxLayout, QMessageBox, QPushButton, QVBoxLayout, QWidget


class GraphWindow(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window

        self.setWindowTitle("Graph Window")

        self.figure = Figure()
        self.axes = self.figure.add_subplot(111)
        self.axes.set_xlabel("Time (s)")
        self.axes.set_ylabel("Temperature (°C)")
        self.canvas = FigureCanvasQTAgg(self.figure)

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])

        self.draw_button = QPushButton("Draw")
        self.clear_button = QPushButton("Clear")
        self.export_button = QPushButton("Export to CSV")

        self.draw_button.clicked.connect(self.draw_graph)
        self.clear_button.clicked.connect(self.clear_graph)
        self.export_button.clicked.connect(self.export_csv)

        controls_layout = QVBoxLayout()
        controls_layout.addWidget(self.body_combo)
        controls_layout.addWidget(self.draw_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addWidget(self.export_button)
        controls_layout.addStretch()

        layout = QHBoxLayout(self)
        layout.addWidget(self.canvas, stretch=1)
        layout.addLayout(controls_layout)

    def draw_graph(self):
        times = self.main_window.time_history
        if not times:
            QMessageBox.information(self, "No Data", "Run the simulation first to collect data.")
            return

        selected_body = self.body_combo.currentText()
        if selected_body == "Body 1":
            temps = self.main_window.body1_temp_history
            color = "red"
        else:
            temps = self.main_window.body2_temp_history
            color = "blue"

        self.axes.plot(times, temps, color=color, linewidth=2, label=selected_body)
        self.axes.legend()
        self.axes.grid(True)
        self.canvas.draw()

    def clear_graph(self):
        self.axes.clear()
        self.axes.set_xlabel("Time (s)")
        self.axes.set_ylabel("Temperature (°C)")
        self.axes.grid(True)
        self.canvas.draw()

    def export_csv(self):
        times = self.main_window.time_history
        t1_list = self.main_window.body1_temp_history
        t2_list = self.main_window.body2_temp_history

        if not times:
            QMessageBox.information(self, "No Data", "Run the simulation first before exporting.")
            return

        filename = "heat_transfer_results.csv"
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Time (s)", "Body 1 Temp (°C)", "Body 2 Temp (°C)"])
            for t, t1, t2 in zip(times, t1_list, t2_list):
                writer.writerow([round(t, 2), round(t1, 2), round(t2, 2)])

        os.startfile(filename)