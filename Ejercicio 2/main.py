import sys
from PyQt6.QtWidgets import QApplication
from model import StudentModel
from view import StudentView
from controller import StudentController

def main():
    app = QApplication(sys.argv)

    # Inicializar componentes MVC
    model = StudentModel()
    view = StudentView()
    controller = StudentController(model, view)

    # Mostrar la vista
    view.show()

    # Ejecutar el bucle de eventos
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
