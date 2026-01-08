from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTableWidget, QTableWidgetItem, QFormLayout,
    QGroupBox, QMessageBox, QComboBox, QSpinBox, QDoubleSpinBox,
    QDialog, QDialogButtonBox, QTabWidget
)
from controllers.product_controller import ProductController


class ProductsView(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.categories = []
        self.init_ui()
        self.load_data()

    def init_ui(self):
        layout = QVBoxLayout()

        # Tabs for products and categories
        self.tab_widget = QTabWidget()

        # Products tab
        products_tab = QWidget()
        products_layout = QVBoxLayout()

        # Products header
        header_layout = QHBoxLayout()
        title = QLabel("Gestion des Produits")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        header_layout.addWidget(title)
        header_layout.addStretch()

        add_product_btn = QPushButton("Nouveau Produit")
        add_product_btn.clicked.connect(self.add_product)
        header_layout.addWidget(add_product_btn)

        products_layout.addLayout(header_layout)

        # Products table
        self.products_table = QTableWidget()
        self.products_table.setColumnCount(8)
        self.products_table.setHorizontalHeaderLabels([
            "ID", "Nom", "Catégorie", "Prix Achat", "Prix Vente",
            "Stock Min", "Stock Actuel", "Actions"
        ])
        self.products_table.horizontalHeader().setStretchLastSection(True)
        products_layout.addWidget(self.products_table)

        products_tab.setLayout(products_layout)
        self.tab_widget.addTab(products_tab, "Produits")

        # Categories tab
        categories_tab = QWidget()
        categories_layout = QVBoxLayout()

        cat_header = QHBoxLayout()
        cat_title = QLabel("Gestion des Catégories")
        cat_title.setStyleSheet("font-size: 16px; font-weight: bold;")
        cat_header.addWidget(cat_title)
        cat_header.addStretch()

        add_cat_btn = QPushButton("Nouvelle Catégorie")
        add_cat_btn.clicked.connect(self.add_category)
        cat_header.addWidget(add_cat_btn)

        categories_layout.addLayout(cat_header)

        self.categories_table = QTableWidget()
        self.categories_table.setColumnCount(3)
        self.categories_table.setHorizontalHeaderLabels(["ID", "Nom", "Description"])
        self.categories_table.horizontalHeader().setStretchLastSection(True)
        categories_layout.addWidget(self.categories_table)

        categories_tab.setLayout(categories_layout)
        self.tab_widget.addTab(categories_tab, "Catégories")

        layout.addWidget(self.tab_widget)
        self.setLayout(layout)

    def load_data(self):
        self.load_products()
        self.load_categories()

    def load_products(self):
        try:
            products = ProductController.get_all_products()
            self.products_table.setRowCount(len(products))

            for row, product in enumerate(products):
                self.products_table.setItem(row, 0, QTableWidgetItem(str(product['id'])))
                self.products_table.setItem(row, 1, QTableWidgetItem(product['name']))
                self.products_table.setItem(row, 2, QTableWidgetItem(product['category_name'] or 'N/A'))
                self.products_table.setItem(row, 3, QTableWidgetItem(f"{product['purchase_price']:.2f}"))
                self.products_table.setItem(row, 4, QTableWidgetItem(f"{product['sale_price']:.2f}"))
                self.products_table.setItem(row, 5, QTableWidgetItem(str(product['min_stock'])))
                self.products_table.setItem(row, 6, QTableWidgetItem(str(product['current_stock'])))

                # Actions
                actions_widget = QWidget()
                actions_layout = QHBoxLayout(actions_widget)

                edit_btn = QPushButton("Modifier")
                edit_btn.clicked.connect(lambda checked, p=product: self.edit_product(p))
                actions_layout.addWidget(edit_btn)

                delete_btn = QPushButton("Supprimer")
                delete_btn.clicked.connect(lambda checked, p=product: self.delete_product(p))
                actions_layout.addWidget(delete_btn)

                actions_layout.setContentsMargins(0, 0, 0, 0)
                self.products_table.setCellWidget(row, 7, actions_widget)

        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur chargement produits: {str(e)}")

    def load_categories(self):
        try:
            self.categories = ProductController.get_all_categories()
            self.categories_table.setRowCount(len(self.categories))

            for row, category in enumerate(self.categories):
                self.categories_table.setItem(row, 0, QTableWidgetItem(str(category['id'])))
                self.categories_table.setItem(row, 1, QTableWidgetItem(category['name']))
                self.categories_table.setItem(row, 2, QTableWidgetItem(category['description'] or ''))

        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur chargement catégories: {str(e)}")

    def add_product(self):
        dialog = ProductDialog(self.categories)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            try:
                ProductController.create_product(
                    data['name'], data['category_id'], data['purchase_price'],
                    data['sale_price'], data['min_stock'], data['current_stock']
                )
                self.load_products()
                QMessageBox.information(self, "Succès", "Produit ajouté")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))

    def edit_product(self, product):
        dialog = ProductDialog(self.categories, product)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            try:
                ProductController.update_product(
                    product['id'], data['name'], data['category_id'], data['purchase_price'],
                    data['sale_price'], data['min_stock'], data['current_stock']
                )
                self.load_products()
                QMessageBox.information(self, "Succès", "Produit modifié")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))

    def delete_product(self, product):
        reply = QMessageBox.question(
            self, 'Confirmation',
            f"Supprimer {product['name']} ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            try:
                ProductController.delete_product(product['id'])
                self.load_products()
                QMessageBox.information(self, "Succès", "Produit supprimé")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))

    def add_category(self):
        dialog = CategoryDialog()
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            try:
                ProductController.create_category(data['name'], data['description'])
                self.load_data()
                QMessageBox.information(self, "Succès", "Catégorie ajoutée")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))


class ProductDialog(QDialog):
    def __init__(self, categories, product=None):
        super().__init__()
        self.categories = categories
        self.product = product
        self.setWindowTitle("Produit" if product else "Nouveau Produit")
        self.setModal(True)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        form_layout = QFormLayout()

        self.name_input = QLineEdit(self.product['name'] if self.product else "")
        form_layout.addRow("Nom *:", self.name_input)

        self.category_combo = QComboBox()
        self.category_combo.addItem("Sélectionner une catégorie", None)
        for cat in self.categories:
            self.category_combo.addItem(cat['name'], cat['id'])
        if self.product and self.product['category_id']:
            index = self.category_combo.findData(self.product['category_id'])
            if index >= 0:
                self.category_combo.setCurrentIndex(index)
        form_layout.addRow("Catégorie:", self.category_combo)

        self.purchase_price_input = QDoubleSpinBox()
        self.purchase_price_input.setRange(0, 999999)
        self.purchase_price_input.setValue(self.product['purchase_price'] if self.product else 0)
        form_layout.addRow("Prix Achat:", self.purchase_price_input)

        self.sale_price_input = QDoubleSpinBox()
        self.sale_price_input.setRange(0, 999999)
        self.sale_price_input.setValue(self.product['sale_price'] if self.product else 0)
        form_layout.addRow("Prix Vente:", self.sale_price_input)

        self.min_stock_input = QSpinBox()
        self.min_stock_input.setRange(0, 999999)
        self.min_stock_input.setValue(self.product['min_stock'] if self.product else 0)
        form_layout.addRow("Stock Min:", self.min_stock_input)

        self.current_stock_input = QSpinBox()
        self.current_stock_input.setRange(0, 999999)
        self.current_stock_input.setValue(self.product['current_stock'] if self.product else 0)
        form_layout.addRow("Stock Actuel:", self.current_stock_input)

        layout.addLayout(form_layout)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        self.setLayout(layout)

    def get_data(self):
        return {
            'name': self.name_input.text(),
            'category_id': self.category_combo.currentData(),
            'purchase_price': self.purchase_price_input.value(),
            'sale_price': self.sale_price_input.value(),
            'min_stock': self.min_stock_input.value(),
            'current_stock': self.current_stock_input.value()
        }


class CategoryDialog(QDialog):
    def __init__(self, category=None):
        super().__init__()
        self.category = category
        self.setWindowTitle("Catégorie" if category else "Nouvelle Catégorie")
        self.setModal(True)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        form_layout = QFormLayout()

        self.name_input = QLineEdit(self.category['name'] if self.category else "")
        form_layout.addRow("Nom *:", self.name_input)

        self.description_input = QLineEdit(self.category['description'] if self.category else "")
        form_layout.addRow("Description:", self.description_input)

        layout.addLayout(form_layout)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        self.setLayout(layout)

    def get_data(self):
        return {
            'name': self.name_input.text(),
            'description': self.description_input.text()
        }