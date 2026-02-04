import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# Read data
data = pd.read_csv("sales_data.csv")

# Analyze data
total_quantity = data["Quantity"].sum()
total_sales = (data["Quantity"] * data["Price"]).sum()
average_price = data["Price"].mean()

# Generate PDF
file_name = "Automated_Report.pdf"
c = canvas.Canvas(file_name, pagesize=A4)

c.setFont("Helvetica-Bold", 16)
c.drawString(50, 800, "Automated Sales Report")

c.setFont("Helvetica", 12)
c.drawString(50, 750, f"Total Quantity Sold: {total_quantity}")
c.drawString(50, 720, f"Total Sales Amount: ₹{total_sales}")
c.drawString(50, 690, f"Average Price: ₹{average_price:.2f}")

c.save()

print("Report generated successfully:", file_name)
