import os
import sqlite3
from models import Obstacle, Explosive


class DatabaseManager:
    def __init__(self, db_name=None):
        if db_name is None:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            db_name = os.path.join(base_dir, "raid_calculator.db")
        self.db_name = db_name
        self.init_database()

    def init_database(self):
        """инициализация базы данных"""
        conn = self.get_connection()
        cursor = conn.cursor()

        # Таблица препятствий
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS obstacles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                c4 INTEGER NOT NULL,
                rocket INTEGER NOT NULL,
                satchel INTEGER NOT NULL,
                explosive_ammo INTEGER NOT NULL,
                grenade INTEGER NOT NULL
            )
        ''')

        # таблица взрывчатки
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS explosives (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                display_name TEXT NOT NULL,
                sulfur INTEGER NOT NULL,
                metal INTEGER NOT NULL,
                charcoal INTEGER NOT NULL
            )
        ''')

        conn.commit()
        conn.close()

    def get_connection(self):
        """Получить соединение с БД"""
        return sqlite3.connect(self.db_name)

    def obstacles_exists(self):
        """Проверить, есть ли данные в таблице препятствий"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM obstacles")
        count = cursor.fetchone()[0]
        conn.close()
        return count > 0

    def explosives_exists(self):
        """Проверить, есть ли данные в таблице взрывчатки"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM explosives")
        count = cursor.fetchone()[0]
        conn.close()
        return count > 0

    def init_obstacles(self):
        """инициализация данных о препятствиях"""
        obstacles_data = [
            ("Деревянная стена", 2, 4, 4, 125, 12),
            ("Каменная стена", 8, 16, 22, 1000, 105),
            ("Железная стена", 10, 20, 28, 1250, 135),
            ("МВК стена", 15, 30, 42, 1875, 200),
            ("Деревянная дверь", 1, 2, 2, 63, 6),
            ("Железная дверь", 2, 4, 4, 125, 12),
            ("Гаражная дверь", 7, 14, 18, 875, 90),
            ("Железная потолочная дверь", 1, 2, 2, 63, 6),
            ("МВК дверь", 10, 20, 28, 1250, 135),
            ("Деревянный забор", 1, 2, 2, 63, 6),
            ("Каменный забор", 4, 8, 11, 500, 53)
        ]

        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.executemany('''
            INSERT INTO obstacles (name, c4, rocket, satchel, explosive_ammo, grenade)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', obstacles_data)
        conn.commit()
        conn.close()

    def init_explosives(self):
        """инициализация данных о взрывчатке"""
        explosives_data = [
            ("satchel", "Бобовка", 480, 80, 0),
            ("rocket", "Ракета", 1400, 100, 1950),
            ("explosive_ammo", "Разрывной патрон", 10, 5, 0),
            ("c4", "С4", 2200, 100, 1950),
            ("grenade", "Граната", 120, 50, 0)
        ]

        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.executemany('''
            INSERT INTO explosives (name, display_name, sulfur, metal, charcoal)
            VALUES (?, ?, ?, ?, ?)
        ''', explosives_data)
        conn.commit()
        conn.close()

    def get_all_obstacles(self):
        """Получить все препятствия"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM obstacles")
        rows = cursor.fetchall()
        conn.close()

        return [Obstacle(*row) for row in rows]

    def get_all_explosives(self):
        """Получить всю взрывчатку"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM explosives")
        rows = cursor.fetchall()
        conn.close()

        return [Explosive(*row) for row in rows]

    def add_obstacle(self, obstacle_data):
        """добавить новое препятствие"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO obstacles (name, c4, rocket, satchel, explosive_ammo, grenade)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', obstacle_data)
        conn.commit()
        conn.close()

    def update_obstacle(self, obstacle_id, obstacle_data):
        """обновить данные препятствия"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE obstacles 
            SET name=?, c4=?, rocket=?, satchel=?, explosive_ammo=?, grenade=?
            WHERE id=?
        ''', (*obstacle_data, obstacle_id))
        conn.commit()
        conn.close()