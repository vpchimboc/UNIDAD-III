from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QLineEdit, QPushButton, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QMessageBox)
from PyQt6.QtCore import Qt

class StudentView(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema de Registro de Estudiantes (MVC + MySQL)")
        self.setMinimumSize(700, 500)

        # Widget central y layout principal
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)

        # Formulario de entrada
        self.form_layout = QHBoxLayout()
        
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Nombre")
        
        self.age_input = QLineEdit()
        self.age_input.setPlaceholderText("Edad")
        
        self.grade_input = QLineEdit()
        self.grade_input.setPlaceholderText("Grado")
        
        self.add_button = QPushButton("Registrar Estudiante")
        self.delete_button = QPushButton("Eliminar Seleccionado")
        self.delete_button.setStyleSheet("background-color: #ff4d4d; color: white;")
        
        self.form_layout.addWidget(QLabel("Nombre:"))
        self.form_layout.addWidget(self.name_input)
        self.form_layout.addWidget(QLabel("Edad:"))
        self.form_layout.addWidget(self.age_input)
        self.form_layout.addWidget(QLabel("Grado:"))
        self.form_layout.addWidget(self.grade_input)
        self.form_layout.addWidget(self.add_button)
        
        self.layout.addLayout(self.form_layout)

        # Tabla de estudiantes
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Nombre", "Edad", "Grado"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.layout.addWidget(self.table)
        
        # Botón de eliminar debajo de la tabla
        self.layout.addWidget(self.delete_button)

    def get_student_data(self):
        return {
            "name": self.name_input.text(),
            "age": self.age_input.text(),
            "grade": self.grade_input.text()
        }

    def get_selected_student_id(self):
        selected_items = self.table.selectedItems()
        if selected_items:
            # El ID está en la primera columna (índice 0) de la fila seleccionada
            return int(self.table.item(selected_items[0].row(), 0).text())
        return None

    def clear_inputs(self):
        self.name_input.clear()
        self.age_input.clear()
        self.grade_input.clear()

    def update_table(self, students):
        self.table.setRowCount(0)
        for student in students:
            row_position = self.table.rowCount()
            self.table.insertRow(row_position)
            self.table.setItem(row_position, 0, QTableWidgetItem(str(student.id)))
            self.table.setItem(row_position, 1, QTableWidgetItem(student.name))
            self.table.setItem(row_position, 2, QTableWidgetItem(str(student.age)))
            self.table.setItem(row_position, 3, QTableWidgetItem(student.grade))

    def show_message(self, title, message, icon=QMessageBox.Icon.Information):
        msg = QMessageBox(self)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setIcon(icon)
        msg.exec()
