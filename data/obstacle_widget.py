from PyQt6 import QtWidgets


class ObstacleWidget(QtWidgets.QWidget):
    def __init__(self, obstacle):
        super().__init__()
        self.obstacle = obstacle
        self.setup_ui()

    def setup_ui(self):
        layout = QtWidgets.QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.checkbox = QtWidgets.QCheckBox(self.obstacle.name)
        self.checkbox.setObjectName(f"checkbox_{self.obstacle.name.replace(' ', '_')}")

        self.spinbox = QtWidgets.QSpinBox()
        self.spinbox.setMinimum(1)
        self.spinbox.setMaximum(1000)
        self.spinbox.setValue(1)
        self.spinbox.setObjectName(f"spinbox_{self.obstacle.name.replace(' ', '_')}")
        self.spinbox.setVisible(False)

        self.checkbox.toggled.connect(self.spinbox.setVisible)

        layout.addWidget(self.checkbox)
        layout.addWidget(self.spinbox)
        layout.addStretch()

    def is_checked(self):
        return self.checkbox.isChecked()

    def get_count(self):
        return self.spinbox.value()

    def clear(self):
        self.checkbox.setChecked(False)
        self.spinbox.setValue(1)