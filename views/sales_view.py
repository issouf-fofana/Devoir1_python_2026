from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTableWidget, QTableWidgetItem, QComboBox, QSpinBox,
    QMessageBox, QDialog, QDialogButtonBox, QFormLayout,
    QGroupBox, QListWidget, QListWidgetItem
)
from controllers.sale_controller import SaleController
from controllers.client_controller import ClientController
from controllers.product_controller import ProductController


class SalesView(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.clients = []
        self.products = []
        self.init_ui()
        self.load_data()

    def init_ui(self):
        layout = QVBoxLayout()

        # Header
        header_layout = QHBoxLayout()
        title = QLabel("Gestion des Ventes")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        header_layout.addWidget(title)
        header_layout.addStretch()

        new_sale_btn = QPushButton("Nouvelle Vente")
        new_sale_btn.clicked.connect(self.new_sale)
        header_layout.addWidget(new_sale_btn)

        layout.addLayout(header_layout)

        # Sales table
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "ID", "Date", "Client", "Vendeur", "Total", "Statut", "Actions"
        ])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)

        self.setLayout(layout)

    def load_data(self):
        self.load_clients()
        self.load_products()
        self.load_sales()

    def load_clients(self):
        try:
            self.clients = ClientController.get_all_clients()
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur chargement clients: {str(e)}")

    def load_products(self):
        try:
            self.products = ProductController.get_all_products()
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur chargement produits: {str(e)}")

    def load_sales(self):
        try:
            sales = SaleController.get_all_sales()
            self.table.setRowCount(len(sales))

            for row, sale in enumerate(sales):
                self.table.setItem(row, 0, QTableWidgetItem(str(sale['id'])))
                self.table.setItem(row, 1, QTableWidgetItem(str(sale['date'])))
                self.table.setItem(row, 2, QTableWidgetItem(
                    f"{sale['first_name']} {sale['last_name']}" if sale['first_name'] else 'N/A'
                ))
                self.table.setItem(row, 3, QTableWidgetItem(sale['username']))
                self.table.setItem(row, 4, QTableWidgetItem(f"{sale['total']:.2f} FCFA"))
                self.table.setItem(row, 5, QTableWidgetItem(sale['status']))

                # Actions
                actions_widget = QWidget()
                actions_layout = QHBoxLayout(actions_widget)

                view_btn = QPushButton("Voir")
                view_btn.clicked.connect(lambda checked, s=sale: self.view_sale(s))
                actions_layout.addWidget(view_btn)

                if sale['status'] == 'pending':
                    pay_btn = QPushButton("Payer")
                    pay_btn.clicked.connect(lambda checked, s=sale: self.pay_sale(s))
                    actions_layout.addWidget(pay_btn)

                actions_layout.setContentsMargins(0, 0, 0, 0)
                self.table.setCellWidget(row, 6, actions_widget)

        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur chargement ventes: {str(e)}")

    def new_sale(self):
        dialog = NewSaleDialog(self.clients, self.products, self.user)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            try:
                SaleController.create_sale(data['client_id'], self.user['id'], data['items'])
                self.load_sales()
                QMessageBox.information(self, "Succès", "Vente créée avec succès")
                # Refresh dashboard
                main_window = self.parent().parent()
                if hasattr(main_window, 'dashboard_view'):
                    main_window.dashboard_view.refresh()
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))

    def view_sale(self, sale):
        try:
            full_sale = SaleController.get_sale_by_id(sale['id'])
            dialog = SaleDetailDialog(full_sale)
            dialog.exec()
        except Exception as e:
            QMessageBox.critical(self, "Erreur", str(e))

    def pay_sale(self, sale):
        reply = QMessageBox.question(
            self, 'Confirmation',
            f"Marquer la vente #{sale['id']} comme payée ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            try:
                SaleController.update_sale_status(sale['id'], 'paid')
                self.load_sales()
                QMessageBox.information(self, "Succès", "Vente marquée comme payée")
                # Refresh dashboard
                main_window = self.parent().parent()
                if hasattr(main_window, 'dashboard_view'):
                    main_window.dashboard_view.refresh()
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))


class NewSaleDialog(QDialog):
    def __init__(self, clients, products, user):
        super().__init__()
        self.clients = clients
        self.products = products
        self.user = user
        self.cart = []
        self.setWindowTitle("Nouvelle Vente")
        self.setModal(True)
        self.resize(800, 600)
        self.init_ui()

    def init_ui(self):
        layout = QHBoxLayout()

        # Left panel - Client and products
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)

        # Client selection
        client_group = QGroupBox("Client")
        client_layout = QVBoxLayout(client_group)

        self.client_combo = QComboBox()
        self.client_combo.addItem("Sélectionner un client", None)
        for client in self.clients:
            self.client_combo.addItem(
                f"{client['first_name']} {client['last_name']}",
                client['id']
            )
        client_layout.addWidget(self.client_combo)

        left_layout.addWidget(client_group)

        # Product selection
        product_group = QGroupBox("Ajouter Produit")
        product_layout = QVBoxLayout(product_group)

        self.product_combo = QComboBox()
        self.product_combo.addItem("Sélectionner un produit", None)
        for product in self.products:
            self.product_combo.addItem(
                f"{product['name']} - {product['sale_price']:.2f} FCFA",
                product['id']
            )
        product_layout.addWidget(self.product_combo)

        self.quantity_spin = QSpinBox()
        self.quantity_spin.setRange(1, 999)
        self.quantity_spin.setValue(1)
        product_layout.addWidget(QLabel("Quantité:"))
        product_layout.addWidget(self.quantity_spin)

        add_btn = QPushButton("Ajouter au panier")
        add_btn.clicked.connect(self.add_to_cart)
        product_layout.addWidget(add_btn)

        left_layout.addWidget(product_group)

        # Right panel - Cart
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)

        cart_group = QGroupBox("Panier")
        cart_layout = QVBoxLayout(cart_group)

        self.cart_list = QListWidget()
        cart_layout.addWidget(self.cart_list)

        self.total_label = QLabel("Total: 0.00 FCFA")
        self.total_label.setStyleSheet("font-weight: bold; font-size: 14px;")
        cart_layout.addWidget(self.total_label)

        remove_btn = QPushButton("Retirer sélection")
        remove_btn.clicked.connect(self.remove_from_cart)
        cart_layout.addWidget(remove_btn)

        right_layout.addWidget(cart_group)

        layout.addWidget(left_panel, 1)
        layout.addWidget(right_panel, 1)

        # Buttons
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        right_layout.addWidget(buttons)

        self.setLayout(layout)

    def add_to_cart(self):
        product_id = self.product_combo.currentData()
        quantity = self.quantity_spin.value()

        if not product_id:
            QMessageBox.warning(self, "Erreur", "Sélectionnez un produit")
            return

        product = next((p for p in self.products if p['id'] == product_id), None)
        if not product:
            return

        if product['current_stock'] < quantity:
            QMessageBox.warning(self, "Erreur", "Stock insuffisant")
            return

        # Check if already in cart
        existing_item = next((item for item in self.cart if item['product_id'] == product_id), None)
        if existing_item:
            existing_item['quantity'] += quantity
        else:
            self.cart.append({
                'product_id': product_id,
                'name': product['name'],
                'quantity': quantity,
                'price': product['sale_price']
            })

        self.update_cart_display()

    def remove_from_cart(self):
        current_row = self.cart_list.currentRow()
        if current_row >= 0:
            del self.cart[current_row]
            self.update_cart_display()

    def update_cart_display(self):
        self.cart_list.clear()
        total = 0

        for item in self.cart:
            subtotal = item['quantity'] * item['price']
            total += subtotal
            self.cart_list.addItem(
                f"{item['name']} - {item['quantity']} x {item['price']:.2f} = {subtotal:.2f} FCFA"
            )

        self.total_label.setText(f"Total: {total:.2f} FCFA")

    def get_data(self):
        client_id = self.client_combo.currentData()
        if not client_id:
            raise ValueError("Sélectionnez un client")

        if not self.cart:
            raise ValueError("Le panier est vide")

        return {
            'client_id': client_id,
            'items': [{'product_id': item['product_id'], 'quantity': item['quantity']} for item in self.cart]
        }


class SaleDetailDialog(QDialog):
    def __init__(self, sale):
        super().__init__()
        self.sale = sale
        self.setWindowTitle(f"Vente #{sale['id']}")
        self.setModal(True)
        self.resize(600, 400)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        # Sale info
        info_layout = QFormLayout()
        info_layout.addRow("Date:", QLabel(str(self.sale['date'])))
        info_layout.addRow("Client:", QLabel(
            f"{self.sale['first_name']} {self.sale['last_name']}" if self.sale['first_name'] else 'N/A'
        ))
        info_layout.addRow("Vendeur:", QLabel(self.sale['username']))
        info_layout.addRow("Total:", QLabel(f"{self.sale['total']:.2f} FCFA"))
        info_layout.addRow("Statut:", QLabel(self.sale['status']))

        layout.addLayout(info_layout)

        # Items table
        items_group = QGroupBox("Articles")
        items_layout = QVBoxLayout(items_group)

        self.items_table = QTableWidget()
        self.items_table.setColumnCount(4)
        self.items_table.setHorizontalHeaderLabels(["Produit", "Quantité", "Prix Unit.", "Sous-total"])

        if 'items' in self.sale and self.sale['items']:
            self.items_table.setRowCount(len(self.sale['items']))
            for row, item in enumerate(self.sale['items']):
                self.items_table.setItem(row, 0, QTableWidgetItem(item['product_name']))
                self.items_table.setItem(row, 1, QTableWidgetItem(str(item['quantity'])))
                self.items_table.setItem(row, 2, QTableWidgetItem(f"{item['unit_price']:.2f}"))
                self.items_table.setItem(row, 3, QTableWidgetItem(f"{item['quantity'] * item['unit_price']:.2f}"))

        items_layout.addWidget(self.items_table)
        layout.addWidget(items_group)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        self.setLayout(layout)