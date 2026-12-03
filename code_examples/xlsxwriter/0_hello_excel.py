import xlsxwriter

# Create an new Excel file
workbook = xlsxwriter.Workbook("0_hello_excel.xlsx")

# Add a worksheet
worksheet = workbook.add_worksheet()

# Add tests to a cell
worksheet.write("A1", "Hello Excel")

# Close down the workbook
workbook.close()
