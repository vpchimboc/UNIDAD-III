from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QTableView, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QStandardItemModel, QStandardItem

class ProductView(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestión de Productos (MVC)")
        self.setGeometry(100, 100, 800, 600)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)

        self._create_input_widgets()
        self._create_table_view()
        self._create_buttons()

    def _create_input_widgets(self):
        input_layout = QHBoxLayout()

        self.name_label = QLabel("Nombre:")
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Ingrese el nombre del producto")

        self.price_label = QLabel("Precio:")
        self.price_input = QLineEdit()
        self.price_input.setPlaceholderText("Ingrese el precio del producto")

        input_layout.addWidget(self.name_label)
        input_layout.addWidget(self.name_input)
        input_layout.addWidget(self.price_label)
        input_layout.addWidget(self.price_input)

        self.layout.addLayout(input_layout)

    def _create_table_view(self):
        self.table_view = QTableView()
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels(["ID", "Nombre", "Precio"])
        self.table_view.setModel(self.table_model)
        self.table_view.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        self.table_view.setSelectionMode(QTableView.SelectionMode.SingleSelection)
        self.table_view.horizontalHeader().setStretchLastSection(True)
        self.layout.addWidget(self.table_view)

    def _create_buttons(self):
        button_layout = QHBoxLayout()

        self.add_button = QPushButton("Añadir Producto")
        self.update_button = QPushButton("Actualizar Producto")
        self.delete_button = QPushButton("Eliminar Producto")

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.delete_button)

        self.layout.addLayout(button_layout)

    def get_product_data(self):
        name = self.name_input.text()
        price_text = self.price_input.text()
        try:
            price = float(price_text)
        except ValueError:
            QMessageBox.warning(self, "Error de Entrada", "El precio debe ser un número válido.")
            return None, None
        return name, price

    def display_products(self, products):
        self.table_model.setRowCount(0) # Clear existing data
        for product in products:
            item_id = QStandardItem(str(product["id"]))
            item_name = QStandardItem(product["name"])
            item_price = QStandardItem(str(product["price"]))
            self.table_model.appendRow([item_id, item_name, item_price])

    def get_selected_product_id(self):
        selection_model = self.table_view.selectionModel()
        indexes = selection_model.selectedRows()
        if indexes:
            row = indexes[0].row()
            item = self.table_model.item(row, 0) # ID is in the first column
            return int(item.text())
        return None

    def clear_inputs(self):
        self.name_input.clear()
        self.price_input.clear()

    def show_error_message(self, title, message):
        QMessageBox.critical(self, title, message)

    def show_info_message(self, title, message):
        QMessageBox.information(self, title, message)
