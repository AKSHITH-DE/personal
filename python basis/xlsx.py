# # Reading mode
# from openpyxl import load_workbook

# # data_only=True reads calculated formula results instead of formula strings
# wb = load_workbook(r"C:\Users\MAHIPATHI\Downloads\sample-1000-rows.xlsx", data_only=True)
# ws = wb["Data-1"]

# # 1. Read all rows
# for row in ws.iter_rows(values_only=True):
#   print(row)

# # 2. Read a specific cell directly (1-based row/column or Excel coordinate)
# print("Row 3, Col 2:", ws.cell(row=3, column=2).value)  # 'Alice'
# print("Cell B5:      ", ws["B5"].value)  # 'Designer'

# # # Writing mode
# from openpyxl import Workbook

# wb = Workbook()
# ws = wb.active
# ws.title = "Employees"

# # Add header and data rows
# ws.append(["Name", "Role", "Salary"])
# ws.append(["Alice", "Engineer", 95000])
# ws.append(["Bob", "engk", 82000])

# wb.save(r"C:\Users\MAHIPATHI\Downloads\employees.xlsx")

# #Append mode
from openpyxl import load_workbook

# Load the existing workbook into memory
wb = load_workbook(r"C:\Users\MAHIPATHI\Downloads\employees.xlsx")
ws = wb["Employees"]

# Append new rows to the bottom of the sheet
ws.append(["Charlie", "Manager", 105000])
ws.append(["Diana", "Analyst", 88000])

# Save changes back to the file
wb.save(r"C:\Users\MAHIPATHI\Downloads\employees.xlsx")