from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PySide6.QtWidgets import QComboBox, QHBoxLayout, QPushButton, QVBoxLayout, QWidget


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

        controls_layout = QVBoxLayout()
        controls_layout.addWidget(self.body_combo)
        controls_layout.addWidget(self.draw_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addWidget(self.export_button)
        controls_layout.addStretch()

        layout = QHBoxLayout(self)
        layout.addWidget(self.canvas, stretch=1)
        layout.addLayout(controls_layout)
