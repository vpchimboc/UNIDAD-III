import mysql.connector
from mysql.connector import Error

class Student:
    def __init__(self, id, name, age, grade):
        self.id = id
        self.name = name
        self.age = age
        self.grade = grade

class StudentModel:
    def __init__(self, host='localhost', database='school_db', user='root', password=''):
        self.config = {
            'host': host,
            'database': database,
            'user': user,
            'password': password
        }
        self._create_database_and_table()

    def _get_connection(self, include_db=True):
        config = self.config.copy()
        if not include_db:
            config.pop('database')
        return mysql.connector.connect(**config)

    def _create_database_and_table(self):
        try:
            # Crear base de datos si no existe
            conn = self._get_connection(include_db=False)
            cursor = conn.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.config['database']}")
            conn.close()

            # Crear tabla si no existe
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    age INT NOT NULL,
                    grade VARCHAR(50) NOT NULL
                )
            """)
            conn.commit()
            conn.close()
        except Error as e:
            print(f"Error al inicializar la base de datos: {e}")

    def add_student(self, name, age, grade):
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            query = "INSERT INTO students (name, age, grade) VALUES (%s, %s, %s)"
            cursor.execute(query, (name, age, grade))
            conn.commit()
            conn.close()
            return True
        except Error as e:
            print(f"Error al añadir estudiante: {e}")
            return False

    def get_all_students(self):
        students = []
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, age, grade FROM students")
            rows = cursor.fetchall()
            for row in rows:
                students.append(Student(*row))
            conn.close()
        except Error as e:
            print(f"Error al obtener estudiantes: {e}")
        return students

    def delete_student(self, student_id):
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            query = "DELETE FROM students WHERE id = %s"
            cursor.execute(query, (student_id,))
            conn.commit()
            conn.close()
            return True
        except Error as e:
            print(f"Error al eliminar estudiante: {e}")
            return False
