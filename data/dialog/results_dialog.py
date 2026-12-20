from PyQt6 import QtWidgets
from exporter import export_results_to_file, format_results_text


class ResultsDialog(QtWidgets.QDialog):
    def __init__(self, results, parent=None):
        super().__init__(parent)
        self.results = results
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Результаты расчета")
        self.resize(500, 400)

        layout = QtWidgets.QVBoxLayout(self)

        self.text_edit = QtWidgets.QPlainTextEdit()
        self.text_edit.setReadOnly(True)
        self.text_edit.setPlainText(format_results_text(self.results))

        layout.addWidget(self.text_edit)

        button_box = QtWidgets.QDialogButtonBox(
            QtWidgets.QDialogButtonBox.StandardButton.Ok
            | QtWidgets.QDialogButtonBox.StandardButton.Save
        )
        button_box.accepted.connect(self.accept)
        button_box.button(QtWidgets.QDialogButtonBox.StandardButton.Save).clicked.connect(
            self.save_results
        )

        layout.addWidget(button_box)

    def format_results(self):
        """Форматирование результатов для отображения"""
        return format_results_text(self.results)

    def save_results(self):
        """Сохранение результатов в .txt или .csv"""
        filename, selected_filter = QtWidgets.QFileDialog.getSaveFileName(
            self,
            "Сохранить результаты",
            "raid_results.txt",
            "Text Files (*.txt);;CSV Files (*.csv)",
        )

        if filename:
            try:
                saved_path = export_results_to_file(self.results, filename, selected_filter)
                QtWidgets.QMessageBox.information(
                    self,
                    "Успех",
                    f"Результаты сохранены:\n{saved_path}",
                )
            except Exception as e:
                QtWidgets.QMessageBox.critical(
                    self,
                    "Ошибка",
                    f"Не удалось сохранить: {str(e)}",
                )
