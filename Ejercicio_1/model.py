from PyQt6.QtSql import QSqlDatabase, QSqlQuery
from PyQt6.QtCore import QObject, pyqtSignal

class DatabaseModel(QObject):
    dataChanged = pyqtSignal()

    def __init__(self, db_name='products.db'):
        super().__init__()
        self.db = QSqlDatabase.addDatabase('QSQLITE')
        self.db.setDatabaseName(db_name)

    def connect_db(self):
        if not self.db.open():
            print(f"Error al conectar a la base de datos: {self.db.lastError().text()}")
            return False
        self._create_table()
        return True

    def disconnect_db(self):
        self.db.close()

    def _create_table(self):
        query = QSqlQuery(self.db)
        query.exec("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL
            )
        """)
        if query.lastError().isValid():
            print(f"Error al crear la tabla: {query.lastError().text()}")

    def add_product(self, name, price):
        query = QSqlQuery(self.db)
        query.prepare("INSERT INTO products (name, price) VALUES (:name, :price)")
        query.bindValue(":name", name)
        query.bindValue(":price", price)
        if not query.exec():
            print(f"Error al añadir producto: {query.lastError().text()}")
        else:
            self.dataChanged.emit()

    def get_products(self):
        query = QSqlQuery(self.db)
        query.exec("SELECT id, name, price FROM products")
        products = []
        while query.next():
            products.append({
                'id': query.value(0),
                'name': query.value(1),
                'price': query.value(2)
            })
        return products

    def update_product(self, product_id, name, price):
        query = QSqlQuery(self.db)
        query.prepare("UPDATE products SET name = :name, price = :price WHERE id = :id")
        query.bindValue(":name", name)
        query.bindValue(":price", price)
        query.bindValue(":id", product_id)
        if not query.exec():
            print(f"Error al actualizar producto: {query.lastError().text()}")
        else:
            self.dataChanged.emit()

    def delete_product(self, product_id):
        query = QSqlQuery(self.db)
        query.prepare("DELETE FROM products WHERE id = :id")
        query.bindValue(":id", product_id)
        if not query.exec():
            print(f"Error al eliminar producto: {query.lastError().text()}")
        else:
            self.dataChanged.emit()
