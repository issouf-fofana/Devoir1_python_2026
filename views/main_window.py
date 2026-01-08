from PyQt6.QtWidgets import QMainWindow, QTabWidget, QWidget, QVBoxLayout, QLabel, QFrame, QMenuBar, QMenu, QStatusBar, QMessageBox
from controllers.sale_controller import SaleController
from controllers.client_controller import ClientController
from utils.pdf_generator import generate_sales_report_pdf, generate_clients_report_pdf
from utils.excel_exporter import export_sales_to_excel, export_clients_to_excel
from .dashboard_view import DashboardView
from .clients_view import ClientsView
from .products_view import ProductsView
from .sales_view import SalesView
from .users_view import UsersView


class MainWindow(QMainWindow):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle("Gestion Commerciale")
        self.setMinimumSize(1000, 700)

        self.init_ui()
        self.init_menu()
        self.init_status_bar()

    def init_ui(self):
        # Create tab widget
        self.tab_widget = QTabWidget()

        # Create views based on user role
        self.dashboard_view = DashboardView(self.user)
        self.tab_widget.addTab(self.dashboard_view, "Tableau de bord")

        if self.user['role'] in ['admin', 'manager', 'vendeur']:
            self.clients_view = ClientsView(self.user)
            self.tab_widget.addTab(self.clients_view, "Clients")

        if self.user['role'] in ['admin', 'manager', 'vendeur']:
            self.products_view = ProductsView(self.user)
            self.tab_widget.addTab(self.products_view, "Produits")

        if self.user['role'] in ['admin', 'manager', 'vendeur']:
            self.sales_view = SalesView(self.user)
            self.tab_widget.addTab(self.sales_view, "Ventes")

        if self.user['role'] == 'admin':
            self.users_view = UsersView(self.user)
            self.tab_widget.addTab(self.users_view, "Utilisateurs")

        self.setCentralWidget(self.tab_widget)

    def init_menu(self):
        menubar = self.menuBar()

        # File menu
        file_menu = menubar.addMenu('Fichier')
        logout_action = file_menu.addAction('Déconnexion')
        logout_action.triggered.connect(self.logout)
        exit_action = file_menu.addAction('Quitter')
        exit_action.triggered.connect(self.close)

        # Users menu (admin only)
        if self.user['role'] == 'admin':
            users_menu = menubar.addMenu('Utilisateurs')
            manage_users_action = users_menu.addAction('Gérer les utilisateurs')
            manage_users_action.triggered.connect(self.show_users_management)

        # Reports menu
        if self.user['role'] in ['admin', 'manager', 'vendeur']:
            reports_menu = menubar.addMenu('Rapports')
            sales_pdf_action = reports_menu.addAction('Rapport Ventes (PDF)')
            sales_pdf_action.triggered.connect(self.export_sales_pdf)
            sales_excel_action = reports_menu.addAction('Rapport Ventes (Excel)')
            sales_excel_action.triggered.connect(self.export_sales_excel)

    def init_status_bar(self):
        self.status_bar = self.statusBar()
        self.status_bar.showMessage(f"Connecté en tant que {self.user['username']} ({self.user['role']})")

    def logout(self):
        reply = QMessageBox.question(
            self, 'Déconnexion',
            'Êtes-vous sûr de vouloir vous déconnecter ?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            from .login_view import LoginView
            self.login_window = LoginView()
            self.login_window.show()
            self.close()

    def show_users_management(self):
        # Switch to users tab
        for i in range(self.tab_widget.count()):
            if self.tab_widget.tabText(i) == "Utilisateurs":
                self.tab_widget.setCurrentIndex(i)
                break

    def export_sales_pdf(self):
        try:
            sales = SaleController.get_all_sales()
            if not sales:
                QMessageBox.information(self, "Info", "Aucune vente à exporter")
                return

            # Generate filename with timestamp
            from datetime import datetime
            filename = f"rapport_ventes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

            generate_sales_report_pdf(sales, filename)
            QMessageBox.information(self, "Succès", f"Rapport PDF généré: {filename}\n\nFichier sauvegardé dans le dossier de l'application.")
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur génération PDF: {str(e)}")

    def export_sales_excel(self):
        try:
            sales = SaleController.get_all_sales()
            if not sales:
                QMessageBox.information(self, "Info", "Aucune vente à exporter")
                return

            # Generate filename with timestamp
            from datetime import datetime
            filename = f"rapport_ventes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"

            export_sales_to_excel(sales, filename)
            QMessageBox.information(self, "Succès", f"Rapport Excel généré: {filename}\n\nFichier sauvegardé dans le dossier de l'application.")
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur génération Excel: {str(e)}")
