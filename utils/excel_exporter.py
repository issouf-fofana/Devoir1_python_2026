from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import datetime


def export_sales_to_excel(sales_data, filename="rapport_ventes.xlsx"):
    """Export sales data to Excel"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Rapport Ventes"

    # Title
    ws['A1'] = "Rapport des Ventes"
    ws['A1'].font = Font(size=16, bold=True)
    ws.merge_cells('A1:F1')

    # Date
    ws['A2'] = f"Date de génération: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
    ws.merge_cells('A2:F2')

    # Summary
    total_sales = len(sales_data)
    total_revenue = sum(sale['total'] for sale in sales_data if sale['status'] == 'paid')
    pending_sales = len([s for s in sales_data if s['status'] == 'pending'])

    ws['A4'] = "Résumé"
    ws['A4'].font = Font(bold=True)
    ws.merge_cells('A4:B4')

    ws['A5'] = "Total Ventes"
    ws['B5'] = total_sales
    ws['A6'] = "Chiffre d'Affaires"
    ws['B6'] = f"{total_revenue:.2f} FCFA"
    ws['A7'] = "Ventes en Attente"
    ws['B7'] = pending_sales

    # Style summary
    for row in range(5, 8):
        ws[f'A{row}'].font = Font(bold=True)
        ws[f'B{row}'].alignment = Alignment(horizontal='right')

    # Sales table header
    headers = ["ID", "Date", "Client", "Vendeur", "Total", "Statut"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=9, column=col)
        cell.value = header
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
        cell.alignment = Alignment(horizontal='center')

    # Sales data
    for row, sale in enumerate(sales_data, 10):
        ws.cell(row=row, column=1).value = sale['id']
        ws.cell(row=row, column=2).value = str(sale['date'])
        client_name = f"{sale['first_name']} {sale['last_name']}" if sale['first_name'] else 'N/A'
        ws.cell(row=row, column=3).value = client_name
        ws.cell(row=row, column=4).value = sale['username']
        ws.cell(row=row, column=5).value = sale['total']
        ws.cell(row=row, column=6).value = sale['status']

        # Format total column
        ws.cell(row=row, column=5).number_format = '#,##0.00 "FCFA"'

    # Auto-adjust column widths
    for col in range(1, 7):
        max_length = 0
        for row in range(1, len(sales_data) + 10):
            cell_value = str(ws.cell(row=row, column=col).value or "")
            max_length = max(max_length, len(cell_value))
        ws.column_dimensions[chr(64 + col)].width = min(max_length + 2, 30)

    wb.save(filename)
    return filename


def export_clients_to_excel(clients_data, filename="rapport_clients.xlsx"):
    """Export clients data to Excel"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Rapport Clients"

    # Title
    ws['A1'] = "Rapport des Clients"
    ws['A1'].font = Font(size=16, bold=True)
    ws.merge_cells('A1:E1')

    # Date
    ws['A2'] = f"Date de génération: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
    ws.merge_cells('A2:E2')

    # Clients table header
    headers = ["ID", "Prénom", "Nom", "Téléphone", "Email"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=4, column=col)
        cell.value = header
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
        cell.alignment = Alignment(horizontal='center')

    # Clients data
    for row, client in enumerate(clients_data, 5):
        ws.cell(row=row, column=1).value = client['id']
        ws.cell(row=row, column=2).value = client['first_name']
        ws.cell(row=row, column=3).value = client['last_name']
        ws.cell(row=row, column=4).value = client['phone'] or ''
        ws.cell(row=row, column=5).value = client['email'] or ''

    # Auto-adjust column widths
    for col in range(1, 6):
        max_length = 0
        for row in range(1, len(clients_data) + 5):
            cell_value = str(ws.cell(row=row, column=col).value or "")
            max_length = max(max_length, len(cell_value))
        ws.column_dimensions[chr(64 + col)].width = min(max_length + 2, 30)

    wb.save(filename)
    return filename