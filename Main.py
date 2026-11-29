import sys
from PySide6.QtCore import Qt, QTimer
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
    QMessageBox,
    QCheckBox,
    QComboBox, 
)

from about_window import AboutWindow
from GraphWindow import GraphWindow
from Body import Body


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.materials = {
            "Custom": None,
            "Copper": 385.0,
            "Iron": 450.0,
            "Aluminum": 900.0,
            "Glass": 840.0,
            "Water": 4184.0,
        }
        self.setupUI()
        self.body1 = None
        self.body2 = None
        self.conductivity = 0.0
        self.dt = 0.1
        self.elapsed_time = 0.0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)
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

        self.left_material_combo = QComboBox()
        self.left_material_combo.addItems(self.materials.keys())
        self.left_material_combo.currentTextChanged.connect(self.left_material_changed)

        left_layout = QVBoxLayout()
        left_layout.addLayout(left_visual_layout)
        left_layout.addLayout(self._create_input_row("Temp.", self.left_temp_spin))
        left_layout.addLayout(self._create_input_row("Mass", self.left_mass_spin))
        left_layout.addLayout(self._create_input_row("H. Cap.", self.left_hcap_spin))
        left_layout.addLayout(self._create_input_row("Material", self.left_material_combo))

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
        self.start_button.toggled.connect(self.start_stop_button_method)

        self.reset_button = QPushButton("Reset")
        self.reset_button.clicked.connect(self.reset_simulation)

        self.auto_stop_checkbox = QCheckBox("Auto-stop at equilibrium: On")
        self.auto_stop_checkbox.setChecked(True)
        self.auto_stop_checkbox.toggled.connect(self.auto_stop_checkbox_toggled)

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
        center_layout.addWidget(self.reset_button)
        center_layout.addWidget(self.auto_stop_checkbox)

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

        self.right_material_combo = QComboBox()
        self.right_material_combo.addItems(self.materials.keys())
        self.right_material_combo.currentTextChanged.connect(self.right_material_changed)

        right_layout = QVBoxLayout()
        right_layout.addLayout(right_visual_layout)
        right_layout.addLayout(self._create_input_row("Temp.", self.right_temp_spin))
        right_layout.addLayout(self._create_input_row("Mass", self.right_mass_spin))
        right_layout.addLayout(self._create_input_row("H. Cap.", self.right_hcap_spin))
        right_layout.addLayout(self._create_input_row("Material", self.right_material_combo))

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

    def auto_stop_checkbox_toggled(self, enabled):
        status = "On" if enabled else "Off"
        self.auto_stop_checkbox.setText(f"Auto-stop at equilibrium: {status}")

    def left_material_changed(self, material_name):
        hcap = self.materials.get(material_name)
        if hcap is not None:
            self.left_hcap_spin.setValue(hcap)

    def right_material_changed(self, material_name):
        hcap = self.materials.get(material_name)
        if hcap is not None:
            self.right_hcap_spin.setValue(hcap)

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

    def start_stop_button_method(self, started):
        if started:
            self.start_button.setText("Stop")

            self.body1 = Body(
                self.left_mass_spin.value(),
                self.left_hcap_spin.value(),
                self.left_temp_spin.value(),
            )
            self.body2 = Body(
                self.right_mass_spin.value(),
                self.right_hcap_spin.value(),
                self.right_temp_spin.value(),
            )
            self.conductivity = self.conductivity_spin.value()

            self.elapsed_time = 0.0
            self.time_history = [0.0]
            self.body1_temp_history = [self.body1.temperature]
            self.body2_temp_history = [self.body2.temperature]

            self.timer.start(int(self.dt * 1000))
        else:
            self.start_button.setText("Start")
            self.timer.stop()

    def timer_method(self):
        i1 = self.conductivity * (self.body2.temperature - self.body1.temperature)
        dq1 = i1 * self.dt
        dq2 = -dq1

        new_t1 = self.body1.add_heat(dq1)
        new_t2 = self.body2.add_heat(dq2)

        self.elapsed_time += self.dt
        self.time_history.append(self.elapsed_time)
        self.body1_temp_history.append(new_t1)
        self.body2_temp_history.append(new_t2)

        self.left_slider.setValue(int(round(new_t1)))
        self.right_slider.setValue(int(round(new_t2)))
        self.left_temp_spin.setValue(new_t1)
        self.right_temp_spin.setValue(new_t2)

        if self.auto_stop_checkbox.isChecked() and abs(new_t1 - new_t2) < 0.1:
            self.start_button.setChecked(False)
            QMessageBox.information(
                self,
                "Equilibrium Reached",
                f"Thermal equilibrium reached at {new_t1:.1f} °C after {self.elapsed_time:.1f} seconds.",
            )

    def reset_simulation(self):
        self.timer.stop()
        self.start_button.setChecked(False)
        self.start_button.setText("Start")

        self.left_material_combo.setCurrentText("Custom")
        self.right_material_combo.setCurrentText("Custom")
        self.left_slider.setValue(200)
        self.right_slider.setValue(0)
        self.left_mass_spin.setValue(10.00)
        self.right_mass_spin.setValue(10.00)
        self.left_hcap_spin.setValue(0.40)
        self.right_hcap_spin.setValue(0.40)
        self.conductivity_spin.setValue(1.00)

        self.elapsed_time = 0.0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []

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