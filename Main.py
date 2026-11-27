import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractSpinBox,
    QApplication,
    QDoubleSpinBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSizePolicy,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from about_window import AboutWindow
from GraphWindow import GraphWindow


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()
        self.graph_window = GraphWindow(self)

    def setupUI(self):
        self.setWindowTitle("Heat Transfer Simulation")
        self.setMinimumSize(620, 380)

        self.left_slider = QSlider(Qt.Orientation.Vertical)
        self.left_slider.setRange(0, 200)
        self.left_slider.setValue(200)

        self.left_body_box = QLabel()
        self.left_body_box.setMinimumSize(110, 140)
        self.left_body_box.setStyleSheet("background-color: rgb(255, 0, 0); border-radius: 4px;")
        self.left_body_box.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)

        left_visual_layout = QHBoxLayout()
        left_visual_layout.addWidget(self.left_slider)
        left_visual_layout.addWidget(self.left_body_box)

        self.left_temp_spin = QDoubleSpinBox()
        self.left_temp_spin.setRange(0.0, 200.0)
        self.left_temp_spin.setDecimals(1)
        self.left_temp_spin.setSuffix(" °C")
        self.left_temp_spin.setValue(200.0)
        self.left_temp_spin.setReadOnly(True)
        self.left_temp_spin.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)

        self.left_mass_spin = QDoubleSpinBox()
        self.left_mass_spin.setRange(0.01, 10000.0)
        self.left_mass_spin.setDecimals(2)
        self.left_mass_spin.setSuffix(" kg")
        self.left_mass_spin.setValue(10.00)

        self.left_hcap_spin = QDoubleSpinBox()
        self.left_hcap_spin.setRange(0.01, 10000.0)
        self.left_hcap_spin.setDecimals(2)
        self.left_hcap_spin.setSuffix(" J/kg°C")
        self.left_hcap_spin.setValue(0.40)

        left_layout = QVBoxLayout()
        left_layout.addLayout(left_visual_layout)
        left_layout.addLayout(self._create_input_row("Temp.", self.left_temp_spin))
        left_layout.addLayout(self._create_input_row("Mass", self.left_mass_spin))
        left_layout.addLayout(self._create_input_row("H. Cap.", self.left_hcap_spin))

        self.conductivity_spin = QDoubleSpinBox()
        self.conductivity_spin.setRange(0.01, 10000.0)
        self.conductivity_spin.setDecimals(2)
        self.conductivity_spin.setSuffix(" J/s°C")
        self.conductivity_spin.setValue(1.00)

        self.bridge_bar = QLabel()
        self.bridge_bar.setFixedHeight(26)
        self.bridge_bar.setStyleSheet("background-color: #9e9e9e;")

        self.start_button = QPushButton("Start")
        self.start_button.setObjectName("start_button")
        self.start_button.setCheckable(True)

        self.graphs_button = QPushButton("Graphs")
        self.graphs_button.clicked.connect(self.show_graph_window)
        self.about_button = QPushButton("About")
        self.about_button.clicked.connect(self.show_about_window)

        center_layout = QVBoxLayout()
        center_layout.addWidget(QLabel("Conductivity"), alignment=Qt.AlignmentFlag.AlignCenter)
        center_layout.addWidget(self.conductivity_spin)
        center_layout.addSpacing(25)
        center_layout.addWidget(self.bridge_bar)
        center_layout.addStretch()
        center_layout.addWidget(self.start_button)
        center_layout.addWidget(self.graphs_button)
        center_layout.addWidget(self.about_button)

        self.right_slider = QSlider(Qt.Orientation.Vertical)
        self.right_slider.setRange(0, 200)
        self.right_slider.setValue(0)

        self.right_body_box = QLabel()
        self.right_body_box.setMinimumSize(110, 140)
        self.right_body_box.setStyleSheet("background-color: rgb(0, 0, 0); border-radius: 4px;")
        self.right_body_box.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)

        right_visual_layout = QHBoxLayout()
        right_visual_layout.addWidget(self.right_body_box)
        right_visual_layout.addWidget(self.right_slider)

        self.right_temp_spin = QDoubleSpinBox()
        self.right_temp_spin.setRange(0.0, 200.0)
        self.right_temp_spin.setDecimals(1)
        self.right_temp_spin.setSuffix(" °C")
        self.right_temp_spin.setValue(0.0)
        self.right_temp_spin.setReadOnly(True)
        self.right_temp_spin.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)

        self.right_mass_spin = QDoubleSpinBox()
        self.right_mass_spin.setRange(0.01, 10000.0)
        self.right_mass_spin.setDecimals(2)
        self.right_mass_spin.setSuffix(" kg")
        self.right_mass_spin.setValue(10.00)

        self.right_hcap_spin = QDoubleSpinBox()
        self.right_hcap_spin.setRange(0.01, 10000.0)
        self.right_hcap_spin.setDecimals(2)
        self.right_hcap_spin.setSuffix(" J/kg°C")
        self.right_hcap_spin.setValue(0.40)

        right_layout = QVBoxLayout()
        right_layout.addLayout(right_visual_layout)
        right_layout.addLayout(self._create_input_row("Temp.", self.right_temp_spin))
        right_layout.addLayout(self._create_input_row("Mass", self.right_mass_spin))
        right_layout.addLayout(self._create_input_row("H. Cap.", self.right_hcap_spin))

        main_layout = QHBoxLayout()
        main_layout.addLayout(left_layout)
        main_layout.addLayout(center_layout)
        main_layout.addLayout(right_layout)
        self.setLayout(main_layout)

        self.left_slider.valueChanged.connect(self.left_temperature_changed)
        self.right_slider.valueChanged.connect(self.right_temperature_changed)

    def show_about_window(self):
        about_window = AboutWindow(self)
        about_window.exec()

    def show_graph_window(self):
        self.graph_window.show()

    def left_temperature_changed(self, temp):
        self.left_temp_spin.setValue(temp)
        red = int(temp * 255 / 200)
        self.left_body_box.setStyleSheet(
            f"background-color: rgb({red}, 0, 0); border-radius: 4px;"
        )

    def right_temperature_changed(self, temp):
        self.right_temp_spin.setValue(temp)
        red = int(temp * 255 / 200)
        self.right_body_box.setStyleSheet(
            f"background-color: rgb({red}, 0, 0); border-radius: 4px;"
        )

    def _create_input_row(self, label_text, widget):
        row = QHBoxLayout()
        label = QLabel(label_text)
        label.setMinimumWidth(50)
        row.addWidget(label)
        row.addWidget(widget)
        return row


if __name__ == "__main__":
    app = QApplication(sys.argv)
    with open("style.qss", "r", encoding="utf-8") as f:
        app.setStyleSheet(f.read())

    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())