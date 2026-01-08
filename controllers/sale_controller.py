from models.sale import Sale
from models.product import Product
from models.client import Client


class SaleController:
    @staticmethod
    def get_all_sales():
        return Sale.get_all()

    @staticmethod
    def get_sale_by_id(sale_id):
        sale = Sale.get_by_id(sale_id)
        if sale:
            sale['items'] = Sale.get_items(sale_id)
        return sale

    @staticmethod
    def create_sale(client_id, user_id, items):
        if not items:
            raise ValueError("Au moins un produit est requis")

        # Validate stock
        for item in items:
            product = Product.get_by_id(item['product_id'])
            if not product:
                raise ValueError(f"Produit {item['product_id']} introuvable")

            if product['current_stock'] < item['quantity']:
                raise ValueError(f"Stock insuffisant pour {product['name']}")

            if item['quantity'] <= 0:
                raise ValueError("La quantité doit être positive")

        return Sale.create(client_id, user_id, items)

    @staticmethod
    def update_sale_status(sale_id, status):
        valid_statuses = ['pending', 'paid', 'cancelled']
        if status not in valid_statuses:
            raise ValueError("Statut invalide")

        return Sale.update_status(sale_id, status)

    @staticmethod
    def get_sales_by_period(start_date, end_date):
        return Sale.get_sales_by_period(start_date, end_date)

    @staticmethod
    def get_sale_items(sale_id):
        return Sale.get_items(sale_id)

    @staticmethod
    def get_dashboard_stats():
        # This would be implemented with more complex queries
        # For now, return basic stats
        sales = Sale.get_all()
        total_sales = len(sales)
        total_revenue = sum(s['total'] for s in sales if s['status'] == 'paid')
        pending_sales = len([s for s in sales if s['status'] == 'pending'])

        low_stock = Product.get_low_stock()

        return {
            'total_sales': total_sales,
            'total_revenue': total_revenue,
            'pending_sales': pending_sales,
            'low_stock_count': len(low_stock)
        }