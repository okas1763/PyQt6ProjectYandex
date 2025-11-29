import sys
from PyQt6 import QtWidgets
from database import DatabaseManager
from models import RaidCalculator
from main_window import MainWindow
from dialog.results_dialog import ResultsDialog
from dialog.about_dialog import AboutDialog
from music.music_play import MusicPlay



class RustRaidCalculator:
    def __init__(self):
        self.app = QtWidgets.QApplication(sys.argv)
        self.db = DatabaseManager()
        self.calculator = RaidCalculator()
        self.music = MusicPlay()

        # инициализация данных
        self.init_data()

        self.main_window = MainWindow(self.calculator, self.db, self.show_results, self.show_about)
        self.main_window.setWindowTitle("Rust Raid Calculator v2.0")

    def init_data(self):
        """Инициализация данных в БД"""
        if not self.db.obstacles_exists():
            self.db.init_obstacles()
        if not self.db.explosives_exists():
            self.db.init_explosives()

    def show_results(self, results):
        """показать диалог с результатами"""
        dialog = ResultsDialog(results, self.main_window)
        dialog.exec()

    def show_about(self):
        """Показать диалог 'О программе'"""
        dialog = AboutDialog(self.main_window)
        dialog.exec()

    def run(self):
        """Запуск приложения"""
        self.main_window.show()
        return self.app.exec()


if __name__ == "__main__":
    calculator_app = RustRaidCalculator()
    sys.exit(calculator_app.run())