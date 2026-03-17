from PyQt6.QtWidgets import QMessageBox

class StudentController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

        # Conectar señales de la vista con métodos del controlador
        self.view.add_button.clicked.connect(self.handle_add_student)
        self.view.delete_button.clicked.connect(self.handle_delete_student)
        
        # Cargar datos iniciales
        self.refresh_view()

    def refresh_view(self):
        students = self.model.get_all_students()
        self.view.update_table(students)

    def handle_add_student(self):
        data = self.view.get_student_data()
        
        # Validación básica
        if not data["name"] or not data["age"] or not data["grade"]:
            self.view.show_message("Error", "Todos los campos son obligatorios.", QMessageBox.Icon.Warning)
            return

        try:
            age = int(data["age"])
        except ValueError:
            self.view.show_message("Error", "La edad debe ser un número entero.", QMessageBox.Icon.Warning)
            return

        # Actualizar el modelo (Base de Datos)
        success = self.model.add_student(data["name"], age, data["grade"])
        
        if success:
            self.refresh_view()
            self.view.clear_inputs()
            self.view.show_message("Éxito", "Estudiante registrado correctamente.")
        else:
            self.view.show_message("Error", "No se pudo registrar al estudiante en la base de datos.", QMessageBox.Icon.Critical)

    def handle_delete_student(self):
        student_id = self.view.get_selected_student_id()
        
        if student_id is None:
            self.view.show_message("Error", "Por favor, selecciona un estudiante de la tabla.", QMessageBox.Icon.Warning)
            return

        # Confirmación de eliminación
        confirm = QMessageBox.question(self.view, "Confirmar", "¿Estás seguro de que deseas eliminar este estudiante?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if confirm == QMessageBox.StandardButton.Yes:
            success = self.model.delete_student(student_id)
            if success:
                self.refresh_view()
                self.view.show_message("Éxito", "Estudiante eliminado correctamente.")
            else:
                self.view.show_message("Error", "No se pudo eliminar al estudiante.", QMessageBox.Icon.Critical)
