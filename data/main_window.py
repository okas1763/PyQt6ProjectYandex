import sys

from PyQt6 import QtWidgets, QtGui
from obstacle_widget import ObstacleWidget


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, calculator, db, show_results_callback, show_about_callback):
        super().__init__()
        self.calculator = calculator
        self.db = db
        self.show_results_callback = show_results_callback
        self.show_about_callback = show_about_callback

        self.obstacles = self.db.get_all_obstacles()
        self.explosives = self.db.get_all_explosives()

        self.setup_ui()
        self.setup_menu()
        self.show_start_message()

    def setup_ui(self):
        """Настройка интерфейса"""
        self.setObjectName("main_window")
        self.resize(900, 700)

        # центральный виджет
        self.central_widget = QtWidgets.QWidget()
        self.setCentralWidget(self.central_widget)

        # главный layout
        self.main_layout = QtWidgets.QHBoxLayout(self.central_widget)

        # левая часть - настройки
        self.setup_left_side()

        # правая часть - результаты
        self.setup_right_side()

    def setup_left_side(self):
        """Настройка левой части интерфейса"""
        self.left_side = QtWidgets.QWidget()
        self.left_layout = QtWidgets.QVBoxLayout(self.left_side)

        # группа препятствий с прокруткой
        self.obstacles_group = QtWidgets.QGroupBox("Препятствия")
        self.obstacles_layout = QtWidgets.QVBoxLayout(self.obstacles_group)

        # табло для препятствий
        self.obstacles_scroll = QtWidgets.QScrollArea()
        self.obstacles_scroll.setWidgetResizable(True)
        self.obstacles_scroll_content = QtWidgets.QWidget()
        self.obstacles_scroll_layout = QtWidgets.QVBoxLayout(self.obstacles_scroll_content)

        # добавляем виджеты препятствий
        self.obstacle_widgets = []
        for obstacle in self.obstacles:
            obstacle_widget = ObstacleWidget(obstacle)
            self.obstacles_scroll_layout.addWidget(obstacle_widget)
            self.obstacle_widgets.append(obstacle_widget)

        self.obstacles_scroll_layout.addStretch()
        self.obstacles_scroll.setWidget(self.obstacles_scroll_content)
        self.obstacles_layout.addWidget(self.obstacles_scroll)
        self.left_layout.addWidget(self.obstacles_group)

        # группа взрывчатки
        self.setup_explosives_group()

        # кннопки
        self.setup_buttons()

        self.main_layout.addWidget(self.left_side)

    def setup_explosives_group(self):
        """Настройка группы взрывчатки"""
        self.explosives_group = QtWidgets.QGroupBox("Взрывчатка")
        self.explosives_layout = QtWidgets.QVBoxLayout(self.explosives_group)

        self.explosive_checkboxes = {}
        for explosive in self.explosives:
            checkbox = QtWidgets.QCheckBox(explosive.display_name)
            checkbox.setObjectName(f"checkbox_{explosive.name}")
            self.explosives_layout.addWidget(checkbox)
            self.explosive_checkboxes[explosive.name] = checkbox

        self.left_layout.addWidget(self.explosives_group)

    def setup_buttons(self):
        """Настройка кнопок"""
        self.calculate_button = QtWidgets.QPushButton("Рассчитать рейд")
        self.calculate_button.setObjectName("calculate_button")
        self.calculate_button.clicked.connect(self.calculate)

        self.clear_button = QtWidgets.QPushButton("Очистить")
        self.clear_button.setObjectName("clear_button")
        self.clear_button.clicked.connect(self.clear_all)

        buttons_layout = QtWidgets.QHBoxLayout()
        buttons_layout.addWidget(self.calculate_button)
        buttons_layout.addWidget(self.clear_button)

        self.left_layout.addLayout(buttons_layout)

    def setup_right_side(self):
        """Настройка правой части интерфейса"""
        self.right_side = QtWidgets.QWidget()
        self.right_layout = QtWidgets.QVBoxLayout(self.right_side)

        # текстовое поле для результатов
        self.result_text = QtWidgets.QPlainTextEdit()
        self.result_text.setObjectName("result_text")
        self.result_text.setReadOnly(True)

        # шрифт с фикс шириной
        font = QtGui.QFont("Courier New", 10)
        self.result_text.setFont(font)

        self.right_layout.addWidget(self.result_text)
        self.main_layout.addWidget(self.right_side)

    def setup_menu(self):
        """Настройка меню"""
        menubar = self.menuBar()

        # Меню Файл
        file_menu = menubar.addMenu("Файл")

        export_action = QtGui.QAction("Экспорт результатов...", self)
        export_action.triggered.connect(self.export_results)
        file_menu.addAction(export_action)

        file_menu.addSeparator()

        exit_action = QtGui.QAction("Выход", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

    def show_start_message(self):
        """Показать стартовое сообщение"""
        message = """RUST RAID CALCULATOR v2.0
================================

ИНСТРУКЦИЯ:
1. В левой части выберите препятствия
2. Укажите количество для каждого препятствия
3. Выберите типы взрывчатки для расчета
4. Нажмите 'Рассчитать рейд'

ПРЕПЯТСТВИЯ:
- Отметьте галочкой нужные препятствия
- Укажите количество в поле справа

ВЗРЫВЧАТКА:
- Выберите один или несколько типов

Результаты расчета появятся здесь.

Удачи в рейде! 🎯"""
        self.result_text.setPlainText(message)

    def get_selected_obstacles(self):
        """Получить выбранные препятствия"""
        selected = []
        for widget in self.obstacle_widgets:
            if widget.is_checked():
                obstacle = widget.obstacle
                count = widget.get_count()
                selected.append((obstacle, count))
        return selected

    def get_selected_explosives(self):
        """Получить выбранную взрывчатку"""
        selected = []
        for exp_name, checkbox in self.explosive_checkboxes.items():
            if checkbox.isChecked():
                selected.append(exp_name)
        return selected

    def calculate(self):
        """выполнить расчет"""
        try:
            selected_obstacles = self.get_selected_obstacles()
            selected_explosives = self.get_selected_explosives()

            results = self.calculator.calculate_raid(selected_obstacles, selected_explosives)
            self.show_results_callback(results)

        except ValueError as e:
            QtWidgets.QMessageBox.warning(self, "Ошибка", str(e))
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Ошибка", f"Произошла ошибка: {str(e)}")

    def clear_all(self):
        """Очистить все выборы"""
        for widget in self.obstacle_widgets:
            widget.clear()

        for checkbox in self.explosive_checkboxes.values():
            checkbox.setChecked(False)

        self.show_start_message()

    def export_results(self):
        """Экспорт результатов в файл"""
        filename, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, "Экспорт результатов", "", "Text Files (*.txt);;CSV Files (*.csv)"
        )

        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(self.result_text.toPlainText())
                QtWidgets.QMessageBox.information(self, "Успех", "Результаты успешно экспортированы")
            except Exception as e:
                QtWidgets.QMessageBox.critical(self, "Ошибка", f"Не удалось экспортировать: {str(e)}")