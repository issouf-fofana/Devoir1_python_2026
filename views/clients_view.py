from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTableWidget, QTableWidgetItem, QFormLayout,
    QGroupBox, QMessageBox, QTextEdit, QDialog, QDialogButtonBox
)
from PyQt6.QtCore import Qt
from controllers.client_controller import ClientController


class ClientsView(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.init_ui()
        self.load_clients()

    def init_ui(self):
        layout = QVBoxLayout()

        # Title and search
        header_layout = QHBoxLayout()
        title = QLabel("Gestion des Clients")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        header_layout.addWidget(title)

        header_layout.addStretch()

        search_label = QLabel("Rechercher:")
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Nom, prénom, téléphone, email...")
        self.search_input.textChanged.connect(self.search_clients)

        search_btn = QPushButton("🔍")
        search_btn.clicked.connect(self.search_clients)

        header_layout.addWidget(search_label)
        header_layout.addWidget(self.search_input)
        header_layout.addWidget(search_btn)

        layout.addLayout(header_layout)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Prénom", "Nom", "Téléphone", "Email", "Actions"])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)

        # Buttons
        buttons_layout = QHBoxLayout()

        add_btn = QPushButton("Ajouter Client")
        add_btn.clicked.connect(self.add_client)
        buttons_layout.addWidget(add_btn)

        refresh_btn = QPushButton("Actualiser")
        refresh_btn.clicked.connect(self.load_clients)
        buttons_layout.addWidget(refresh_btn)

        buttons_layout.addStretch()
        layout.addLayout(buttons_layout)

        self.setLayout(layout)

    def load_clients(self):
        try:
            clients = ClientController.get_all_clients()
            self.table.setRowCount(len(clients))

            for row, client in enumerate(clients):
                self.table.setItem(row, 0, QTableWidgetItem(str(client['id'])))
                self.table.setItem(row, 1, QTableWidgetItem(client['first_name']))
                self.table.setItem(row, 2, QTableWidgetItem(client['last_name']))
                self.table.setItem(row, 3, QTableWidgetItem(client['phone'] or ''))
                self.table.setItem(row, 4, QTableWidgetItem(client['email'] or ''))

                # Actions buttons
                actions_widget = QWidget()
                actions_layout = QHBoxLayout(actions_widget)

                edit_btn = QPushButton("Modifier")
                edit_btn.clicked.connect(lambda checked, c=client: self.edit_client(c))
                actions_layout.addWidget(edit_btn)

                delete_btn = QPushButton("Supprimer")
                delete_btn.clicked.connect(lambda checked, c=client: self.delete_client(c))
                actions_layout.addWidget(delete_btn)

                history_btn = QPushButton("Historique")
                history_btn.clicked.connect(lambda checked, c=client: self.show_history(c))
                actions_layout.addWidget(history_btn)

                actions_layout.setContentsMargins(0, 0, 0, 0)
                self.table.setCellWidget(row, 5, actions_widget)

        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur de chargement: {str(e)}")

    def search_clients(self):
        query = self.search_input.text()
        if query:
            try:
                clients = ClientController.search_clients(query)
                self.table.setRowCount(len(clients))
                for row, client in enumerate(clients):
                    self.table.setItem(row, 0, QTableWidgetItem(str(client['id'])))
                    self.table.setItem(row, 1, QTableWidgetItem(client['first_name']))
                    self.table.setItem(row, 2, QTableWidgetItem(client['last_name']))
                    self.table.setItem(row, 3, QTableWidgetItem(client['phone'] or ''))
                    self.table.setItem(row, 4, QTableWidgetItem(client['email'] or ''))
                    # Similar actions setup as above
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Erreur de recherche: {str(e)}")
        else:
            self.load_clients()

    def add_client(self):
        dialog = ClientDialog()
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            try:
                ClientController.create_client(
                    data['first_name'], data['last_name'],
                    data['phone'], data['email'], data['address']
                )
                self.load_clients()
                QMessageBox.information(self, "Succès", "Client ajouté avec succès")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))

    def edit_client(self, client):
        dialog = ClientDialog(client)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            try:
                ClientController.update_client(
                    client['id'], data['first_name'], data['last_name'],
                    data['phone'], data['email'], data['address']
                )
                self.load_clients()
                QMessageBox.information(self, "Succès", "Client modifié avec succès")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))

    def delete_client(self, client):
        reply = QMessageBox.question(
            self, 'Confirmation',
            f"Êtes-vous sûr de vouloir supprimer {client['first_name']} {client['last_name']} ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            try:
                ClientController.delete_client(client['id'])
                self.load_clients()
                QMessageBox.information(self, "Succès", "Client supprimé avec succès")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))

    def show_history(self, client):
        try:
            history = ClientController.get_client_purchase_history(client['id'])
            dialog = HistoryDialog(client, history)
            dialog.exec()
        except Exception as e:
            QMessageBox.critical(self, "Erreur", str(e))


class ClientDialog(QDialog):
    def __init__(self, client=None):
        super().__init__()
        self.client = client
        self.setWindowTitle("Client" if client else "Nouveau Client")
        self.setModal(True)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        form_layout = QFormLayout()

        self.first_name_input = QLineEdit(self.client['first_name'] if self.client else "")
        form_layout.addRow("Prénom *:", self.first_name_input)

        self.last_name_input = QLineEdit(self.client['last_name'] if self.client else "")
        form_layout.addRow("Nom *:", self.last_name_input)

        self.phone_input = QLineEdit(self.client['phone'] if self.client else "")
        form_layout.addRow("Téléphone:", self.phone_input)

        self.email_input = QLineEdit(self.client['email'] if self.client else "")
        form_layout.addRow("Email:", self.email_input)

        self.address_input = QTextEdit(self.client['address'] if self.client else "")
        form_layout.addRow("Adresse:", self.address_input)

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
            'first_name': self.first_name_input.text(),
            'last_name': self.last_name_input.text(),
            'phone': self.phone_input.text(),
            'email': self.email_input.text(),
            'address': self.address_input.toPlainText()
        }


class HistoryDialog(QDialog):
    def __init__(self, client, history):
        super().__init__()
        self.client = client
        self.history = history
        self.setWindowTitle(f"Historique - {client['first_name']} {client['last_name']}")
        self.setModal(True)
        self.resize(600, 400)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        title = QLabel(f"Historique d'achats de {self.client['first_name']} {self.client['last_name']}")
        title.setStyleSheet("font-weight: bold; font-size: 14px;")
        layout.addWidget(title)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Date", "Total", "Statut", "Produits"])
        self.table.horizontalHeader().setStretchLastSection(True)

        self.table.setRowCount(len(self.history))
        for row, sale in enumerate(self.history):
            self.table.setItem(row, 0, QTableWidgetItem(str(sale['date'])))
            self.table.setItem(row, 1, QTableWidgetItem(f"{sale['total']:.2f} FCFA"))
            self.table.setItem(row, 2, QTableWidgetItem(sale['status']))
            self.table.setItem(row, 3, QTableWidgetItem(sale['products'] or 'N/A'))

        layout.addWidget(self.table)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        self.setLayout(layout)