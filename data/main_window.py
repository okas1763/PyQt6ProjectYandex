from PyQt6 import QtWidgets, QtGui
from exporter import export_results_to_file, format_results_text
from obstacle_widget import ObstacleWidget


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, calculator, db, show_results_callback, show_about_callback):
        super().__init__()
        self.calculator = calculator
        self.db = db
        self.show_results_callback = show_results_callback
        self.show_about_callback = show_about_callback
        self.last_results = None

        self.obstacles = self.db.get_all_obstacles()
        self.explosives = self.db.get_all_explosives()

        self.setup_ui()
        self.setup_menu()
        self.show_start_message()

    def setup_ui(self):
        """Настройка интерфейса"""
        self.setObjectName("main_window")
        self.resize(900, 700)

        self.central_widget = QtWidgets.QWidget()
        self.setCentralWidget(self.central_widget)

        self.main_layout = QtWidgets.QHBoxLayout(self.central_widget)

        self.setup_left_side()
        self.setup_right_side()

    def setup_left_side(self):
        """Настройка левой части интерфейса"""
        self.left_side = QtWidgets.QWidget()
        self.left_layout = QtWidgets.QVBoxLayout(self.left_side)

        self.obstacles_group = QtWidgets.QGroupBox("Препятствия")
        self.obstacles_layout = QtWidgets.QVBoxLayout(self.obstacles_group)

        self.obstacles_scroll = QtWidgets.QScrollArea()
        self.obstacles_scroll.setWidgetResizable(True)
        self.obstacles_scroll_content = QtWidgets.QWidget()
        self.obstacles_scroll_layout = QtWidgets.QVBoxLayout(self.obstacles_scroll_content)

        self.obstacle_widgets = []
        for obstacle in self.obstacles:
            obstacle_widget = ObstacleWidget(obstacle)
            self.obstacles_scroll_layout.addWidget(obstacle_widget)
            self.obstacle_widgets.append(obstacle_widget)

        self.obstacles_scroll_layout.addStretch()
        self.obstacles_scroll.setWidget(self.obstacles_scroll_content)
        self.obstacles_layout.addWidget(self.obstacles_scroll)
        self.left_layout.addWidget(self.obstacles_group)

        self.setup_explosives_group()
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

        self.result_text = QtWidgets.QPlainTextEdit()
        self.result_text.setObjectName("result_text")
        self.result_text.setReadOnly(True)

        font = QtGui.QFont("Courier New", 10)
        self.result_text.setFont(font)

        self.right_layout.addWidget(self.result_text)
        self.main_layout.addWidget(self.right_side)

    def setup_menu(self):
        """Настройка меню"""
        menubar = self.menuBar()

        file_menu = menubar.addMenu("Файл")

        export_action = QtGui.QAction("Экспорт результатов...", self)
        export_action.setShortcut(QtGui.QKeySequence.StandardKey.Save)
        export_action.triggered.connect(self.export_results)
        file_menu.addAction(export_action)

        file_menu.addSeparator()

        exit_action = QtGui.QAction("Выход", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        help_menu = menubar.addMenu("Справка")
        about_action = QtGui.QAction("О программе", self)
        about_action.triggered.connect(self.show_about_callback)
        help_menu.addAction(about_action)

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

Результаты расчета появятся здесь."""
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
        """Выполнить расчет и обновить правую панель результатов"""
        try:
            selected_obstacles = self.get_selected_obstacles()
            selected_explosives = self.get_selected_explosives()

            results = self.calculator.calculate_raid(selected_obstacles, selected_explosives)
            self.last_results = results
            self.result_text.setPlainText(format_results_text(results))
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

        self.last_results = None
        self.show_start_message()

    def export_results(self):
        """Экспорт результатов расчёта в файл (.txt или .csv)"""
        if not self.last_results:
            QtWidgets.QMessageBox.warning(
                self,
                "Нет результатов",
                "Сначала выполните расчёт рейда, прежде чем экспортировать результаты.",
            )
            return

        filename, selected_filter = QtWidgets.QFileDialog.getSaveFileName(
            self,
            "Экспорт результатов",
            "raid_results.txt",
            "Text Files (*.txt);;CSV Files (*.csv)",
        )

        if filename:
            try:
                saved_path = export_results_to_file(self.last_results, filename, selected_filter)
                QtWidgets.QMessageBox.information(
                    self,
                    "Успех",
                    f"Результаты успешно экспортированы:\n{saved_path}",
                )
            except Exception as e:
                QtWidgets.QMessageBox.critical(self, "Ошибка", f"Не удалось экспортировать: {str(e)}")
