from PyQt6 import QtWidgets, QtCore


class AboutDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("О программе")
        self.setFixedSize(400, 300)

        layout = QtWidgets.QVBoxLayout(self)

        # заголовок
        title_label = QtWidgets.QLabel("Rust Raid Calculator")
        title_font = title_label.font()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        # версия
        version_label = QtWidgets.QLabel("Версия 2.0")
        version_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        # кнопка OK
        button_box = QtWidgets.QDialogButtonBox(QtWidgets.QDialogButtonBox.StandardButton.Ok)
        button_box.accepted.connect(self.accept)

        layout.addWidget(title_label)
        layout.addWidget(version_label)
        layout.addStretch()
        layout.addWidget(button_box)

