import sys
from PyQt6.QtWidgets import QApplication
from model import DatabaseModel
from view import ProductView
from controller import ProductController

if __name__ == "__main__":
    app = QApplication(sys.argv)

    model = DatabaseModel()
    if not model.connect_db():
        sys.exit(1) # Exit if database connection fails

    view = ProductView()
    controller = ProductController(model=model, view=view)

    view.show()
    sys.exit(app.exec())
