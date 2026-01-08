from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import os
from datetime import datetime


def generate_sales_report_pdf(sales_data, filename="rapport_ventes.pdf"):
    """Generate PDF report for sales"""
    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    title = Paragraph("Rapport des Ventes", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 12))

    # Date
    date_str = f"Date de génération: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
    elements.append(Paragraph(date_str, styles['Normal']))
    elements.append(Spacer(1, 12))

    # Summary
    total_sales = len(sales_data)
    total_revenue = sum(sale['total'] for sale in sales_data if sale['status'] == 'paid')
    pending_sales = len([s for s in sales_data if s['status'] == 'pending'])

    summary_data = [
        ["Total Ventes", str(total_sales)],
        ["Chiffre d'Affaires", f"{total_revenue:.2f} FCFA"],
        ["Ventes en Attente", str(pending_sales)]
    ]

    summary_table = Table(summary_data, colWidths=[2*inch, 2*inch])
    summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    elements.append(summary_table)
    elements.append(Spacer(1, 20))

    # Sales table
    if sales_data:
        table_data = [["ID", "Date", "Client", "Vendeur", "Total", "Statut"]]
        for sale in sales_data:
            client_name = f"{sale['first_name']} {sale['last_name']}" if sale['first_name'] else 'N/A'
            table_data.append([
                str(sale['id']),
                str(sale['date']),
                client_name,
                sale['username'],
                f"{sale['total']:.2f} FCFA",
                sale['status']
            ])

        sales_table = Table(table_data, colWidths=[0.5*inch, 1.5*inch, 2*inch, 1.5*inch, 1.5*inch, 1*inch])
        sales_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(sales_table)

    doc.build(elements)
    return filename


def generate_clients_report_pdf(clients_data, filename="rapport_clients.pdf"):
    """Generate PDF report for clients"""
    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    title = Paragraph("Rapport des Clients", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 12))

    # Date
    date_str = f"Date de génération: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
    elements.append(Paragraph(date_str, styles['Normal']))
    elements.append(Spacer(1, 12))

    # Clients table
    if clients_data:
        table_data = [["ID", "Prénom", "Nom", "Téléphone", "Email"]]
        for client in clients_data:
            table_data.append([
                str(client['id']),
                client['first_name'],
                client['last_name'],
                client['phone'] or '',
                client['email'] or ''
            ])

        clients_table = Table(table_data, colWidths=[0.5*inch, 1.5*inch, 1.5*inch, 2*inch, 2.5*inch])
        clients_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(clients_table)

    doc.build(elements)
    return filename