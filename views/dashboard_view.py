from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame,
    QGridLayout, QPushButton
)
from PyQt6.QtCore import Qt, QTimer
from controllers.sale_controller import SaleController
from controllers.product_controller import ProductController


class DashboardView(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.init_ui()
        self.load_data()
        # Auto-refresh every 10 seconds
        self.timer = QTimer()
        self.timer.timeout.connect(self.refresh)
        self.timer.start(10000)  # 10 seconds

    def init_ui(self):
        layout = QVBoxLayout()

        # Title
        title = QLabel("Tableau de bord")
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 20px;")
        layout.addWidget(title)

        # Stats grid
        stats_layout = QGridLayout()

        # Total sales
        self.total_sales_label = self.create_stat_card("Ventes totales", "0")
        stats_layout.addWidget(self.total_sales_label, 0, 0)

        # Total revenue
        self.total_revenue_label = self.create_stat_card("Chiffre d'affaires", "0 FCFA")
        stats_layout.addWidget(self.total_revenue_label, 0, 1)

        # Pending sales
        self.pending_sales_label = self.create_stat_card("Ventes en attente", "0")
        stats_layout.addWidget(self.pending_sales_label, 1, 0)

        # Low stock alerts
        self.low_stock_label = self.create_stat_card("Alertes stock", "0")
        stats_layout.addWidget(self.low_stock_label, 1, 1)

        layout.addLayout(stats_layout)

        # Quick actions
        actions_layout = QHBoxLayout()

        refresh_btn = QPushButton("Actualiser")
        refresh_btn.clicked.connect(self.refresh)
        actions_layout.addWidget(refresh_btn)

        actions_layout.addStretch()

        if self.user['role'] in ['admin', 'manager', 'vendeur']:
            new_sale_btn = QPushButton("Nouvelle vente")
            new_sale_btn.clicked.connect(self.new_sale)
            actions_layout.addWidget(new_sale_btn)

        if self.user['role'] in ['admin', 'manager']:
            new_product_btn = QPushButton("Nouveau produit")
            new_product_btn.clicked.connect(self.new_product)
            actions_layout.addWidget(new_product_btn)

        actions_layout.addStretch()
        layout.addLayout(actions_layout)

        layout.addStretch()
        self.setLayout(layout)

    def create_stat_card(self, title, value):
        frame = QFrame()
        frame.setFrameStyle(QFrame.Shape.Box)
        frame.setStyleSheet("""
            QFrame {
                border: 1px solid #ccc;
                border-radius: 5px;
                background-color: #f9f9f9;
                padding: 10px;
            }
        """)

        layout = QVBoxLayout(frame)

        title_label = QLabel(title)
        title_label.setStyleSheet("font-weight: bold; color: #666;")
        layout.addWidget(title_label)

        value_label = QLabel(value)
        value_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #333;")
        layout.addWidget(value_label)

        return frame

    def load_data(self):
        try:
            stats = SaleController.get_dashboard_stats()
            self.total_sales_label.layout().itemAt(1).widget().setText(str(stats['total_sales']))
            self.total_revenue_label.layout().itemAt(1).widget().setText(f"{stats['total_revenue']:.2f} FCFA")
            self.pending_sales_label.layout().itemAt(1).widget().setText(str(stats['pending_sales']))
            self.low_stock_label.layout().itemAt(1).widget().setText(str(stats['low_stock_count']))
            # Force UI update
            self.update()
        except Exception as e:
            print(f"Erreur chargement dashboard: {e}")

    def refresh(self):
        self.load_data()

    def new_sale(self):
        # Switch to sales tab
        main_window = self.parent().parent()
        if hasattr(main_window, 'tab_widget'):
            for i in range(main_window.tab_widget.count()):
                if main_window.tab_widget.tabText(i) == "Ventes":
                    main_window.tab_widget.setCurrentIndex(i)
                    if hasattr(main_window.sales_view, 'new_sale'):
                        main_window.sales_view.new_sale()
                    break

    def new_product(self):
        # Switch to products tab
        main_window = self.parent().parent()
        if hasattr(main_window, 'tab_widget'):
            for i in range(main_window.tab_widget.count()):
                if main_window.tab_widget.tabText(i) == "Produits":
                    main_window.tab_widget.setCurrentIndex(i)
                    if hasattr(main_window.products_view, 'new_product'):
                        main_window.products_view.new_product()
                    break