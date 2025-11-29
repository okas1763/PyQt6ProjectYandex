from PyQt6 import QtWidgets, QtCore


class ResultsDialog(QtWidgets.QDialog):
    def __init__(self, results, parent=None):
        super().__init__(parent)
        self.results = results
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Результаты расчета")
        self.resize(500, 400)

        layout = QtWidgets.QVBoxLayout(self)

        # Текстовое поле с результатами
        self.text_edit = QtWidgets.QPlainTextEdit()
        self.text_edit.setReadOnly(True)
        self.text_edit.setPlainText(self.format_results())

        layout.addWidget(self.text_edit)

        # Кнопки
        button_box = QtWidgets.QDialogButtonBox(
            QtWidgets.QDialogButtonBox.StandardButton.Ok |
            QtWidgets.QDialogButtonBox.StandardButton.Save
        )
        button_box.accepted.connect(self.accept)
        button_box.button(QtWidgets.QDialogButtonBox.StandardButton.Save).clicked.connect(self.save_results)

        layout.addWidget(button_box)

    def format_results(self):
        """форматирование результатов для отображения"""
        results = self.results

        text = "РЕЗУЛЬТАТЫ РАСЧЕТА РЕЙДА\n"
        text += "=" * 50 + "\n\n"

        text += "ВЫБРАННЫЕ ПРЕПЯТСТВИЯ:\n"
        for obstacle, count in results['selected_obstacles']:
            text += f"• {obstacle.name}: {count} шт.\n"

        text += "\nНЕОБХОДИМАЯ ВЗРЫВЧАТКА:\n"
        exp_display_names = {
            "c4": "С4",
            "rocket": "Ракеты",
            "satchel": "Бобовки",
            "explosive_ammo": "Разрывные патроны",
            "grenade": "Гранаты"
        }

        for exp_type, amount in results['explosives_needed'].items():
            if amount > 0:
                display_name = exp_display_names.get(exp_type, exp_type)
                text += f"• {display_name}: {amount} шт.\n"

        text += "\nНЕОБХОДИМЫЕ РЕСУРСЫ:\n"
        resources = results['resources']
        text += f"• Сера: {resources['sulfur']:,}\n"
        text += f"• Металл: {resources['metal']:,}\n"
        text += f"• Древесный уголь: {resources['charcoal']:,}\n"

        text += "\n" + "=" * 50 + "\n"
        text += "УДАЧИ В РЕЙДЕ! 🎯"

        return text

    def save_results(self):
        """сохранение результатов в файл"""
        filename, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, "Сохранить результаты", "raid_results.txt", "Text Files (*.txt)"
        )

        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(self.text_edit.toPlainText())
                QtWidgets.QMessageBox.information(self, "Успех", "Результаты сохранены!")
            except Exception as e:
                QtWidgets.QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить: {str(e)}")