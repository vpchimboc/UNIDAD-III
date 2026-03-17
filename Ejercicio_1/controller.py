from PyQt6.QtCore import QObject

class ProductController(QObject):
    def __init__(self, model, view):
        super().__init__()
        self._model = model
        self._view = view
        self._connect_signals()
        self.load_products()

    def _connect_signals(self):
        self._view.add_button.clicked.connect(self.add_product)
        self._view.update_button.clicked.connect(self.update_product)
        self._view.delete_button.clicked.connect(self.delete_product)
        self._model.dataChanged.connect(self.load_products)

    def load_products(self):
        products = self._model.get_products()
        self._view.display_products(products)

    def add_product(self):
        name, price = self._view.get_product_data()
        if name and price is not None:
            self._model.add_product(name, price)
            self._view.clear_inputs()
            self._view.show_info_message("Éxito", "Producto añadido correctamente.")
        else:
            self._view.show_error_message("Error", "Por favor, ingrese un nombre y un precio válidos.")

    def update_product(self):
        product_id = self._view.get_selected_product_id()
        if product_id is None:
            self._view.show_error_message("Error", "Por favor, seleccione un producto para actualizar.")
            return

        name, price = self._view.get_product_data()
        if name and price is not None:
            self._model.update_product(product_id, name, price)
            self._view.clear_inputs()
            self._view.show_info_message("Éxito", "Producto actualizado correctamente.")
        else:
            self._view.show_error_message("Error", "Por favor, ingrese un nombre y un precio válidos.")

    def delete_product(self):
        product_id = self._view.get_selected_product_id()
        if product_id is None:
            self._view.show_error_message("Error", "Por favor, seleccione un producto para eliminar.")
            return

        self._model.delete_product(product_id)
        self._view.clear_inputs()
        self._view.show_info_message("Éxito", "Producto eliminado correctamente.")
