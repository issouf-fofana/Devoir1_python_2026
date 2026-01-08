from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTableWidget, QTableWidgetItem, QFormLayout, QComboBox,
    QMessageBox, QDialog, QDialogButtonBox, QLineEdit
)
from controllers.user_controller import UserController


class UsersView(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.init_ui()
        self.load_users()

    def init_ui(self):
        layout = QVBoxLayout()

        # Header
        header_layout = QHBoxLayout()
        title = QLabel("Gestion des Utilisateurs")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        header_layout.addWidget(title)
        header_layout.addStretch()

        add_user_btn = QPushButton("Nouvel Utilisateur")
        add_user_btn.clicked.connect(self.add_user)
        header_layout.addWidget(add_user_btn)

        layout.addLayout(header_layout)

        # Users table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Nom d'utilisateur", "Rôle", "Actif", "Actions"])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)

        self.setLayout(layout)

    def load_users(self):
        try:
            users = UserController.get_all_users()
            self.table.setRowCount(len(users))

            for row, user in enumerate(users):
                self.table.setItem(row, 0, QTableWidgetItem(str(user['id'])))
                self.table.setItem(row, 1, QTableWidgetItem(user['username']))
                self.table.setItem(row, 2, QTableWidgetItem(user['role']))
                self.table.setItem(row, 3, QTableWidgetItem("Oui" if user['is_active'] else "Non"))

                # Actions
                actions_widget = QWidget()
                actions_layout = QHBoxLayout(actions_widget)

                edit_btn = QPushButton("Modifier")
                edit_btn.clicked.connect(lambda checked, u=user: self.edit_user(u))
                actions_layout.addWidget(edit_btn)

                delete_btn = QPushButton("Supprimer")
                delete_btn.clicked.connect(lambda checked, u=user: self.delete_user(u))
                actions_layout.addWidget(delete_btn)

                if user['id'] != self.user['id']:  # Can't delete self
                    reset_btn = QPushButton("Reset MDP")
                    reset_btn.clicked.connect(lambda checked, u=user: self.reset_password(u))
                    actions_layout.addWidget(reset_btn)

                actions_layout.setContentsMargins(0, 0, 0, 0)
                self.table.setCellWidget(row, 4, actions_widget)

        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur chargement utilisateurs: {str(e)}")

    def add_user(self):
        dialog = UserDialog()
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            try:
                UserController.create_user(data['username'], data['password'], data['role'])
                self.load_users()
                QMessageBox.information(self, "Succès", "Utilisateur ajouté")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))

    def edit_user(self, user):
        dialog = UserDialog(user)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            try:
                UserController.update_user(user['id'], data['username'], data['role'], data['is_active'])
                self.load_users()
                QMessageBox.information(self, "Succès", "Utilisateur modifié")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))

    def delete_user(self, user):
        if user['id'] == self.user['id']:
            QMessageBox.warning(self, "Erreur", "Vous ne pouvez pas vous supprimer vous-même")
            return

        reply = QMessageBox.question(
            self, 'Confirmation',
            f"Supprimer l'utilisateur {user['username']} ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            try:
                UserController.delete_user(user['id'])
                self.load_users()
                QMessageBox.information(self, "Succès", "Utilisateur supprimé")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))

    def reset_password(self, user):
        reply = QMessageBox.question(
            self, 'Confirmation',
            f"Réinitialiser le mot de passe de {user['username']} à 'password123' ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            try:
                UserController.change_password(user['id'], 'password123')
                QMessageBox.information(self, "Succès", "Mot de passe réinitialisé à 'password123'")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", str(e))


class UserDialog(QDialog):
    def __init__(self, user=None):
        super().__init__()
        self.user = user
        self.setWindowTitle("Utilisateur" if user else "Nouvel Utilisateur")
        self.setModal(True)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        form_layout = QFormLayout()

        self.username_input = QLineEdit(self.user['username'] if self.user else "")
        form_layout.addRow("Nom d'utilisateur *:", self.username_input)

        if not self.user:  # Only for new users
            self.password_input = QLineEdit()
            self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
            form_layout.addRow("Mot de passe *:", self.password_input)

        self.role_combo = QComboBox()
        self.role_combo.addItems(['vendeur', 'manager', 'admin'])
        if self.user:
            index = self.role_combo.findText(self.user['role'])
            if index >= 0:
                self.role_combo.setCurrentIndex(index)
        form_layout.addRow("Rôle:", self.role_combo)

        if self.user:
            self.active_combo = QComboBox()
            self.active_combo.addItems(['Oui', 'Non'])
            self.active_combo.setCurrentText("Oui" if self.user['is_active'] else "Non")
            form_layout.addRow("Actif:", self.active_combo)

        layout.addLayout(form_layout)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        self.setLayout(layout)

    def get_data(self):
        data = {
            'username': self.username_input.text(),
            'role': self.role_combo.currentText()
        }

        if not self.user:
            data['password'] = self.password_input.text()

        if self.user and hasattr(self, 'active_combo'):
            data['is_active'] = self.active_combo.currentText() == 'Oui'

        return data