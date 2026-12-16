##--Reading mode

# from pypdf import PdfReader

# with open(r"C:\Users\MAHIPATHI\Downloads\sample.pdf", mode="rb") as file:
#   reader = PdfReader(file)

#   print(f"Total pages: {len(reader.pages)}")

#   # Extract text from the first page (index 0)
#   page = reader.pages[0]
#   print(page.extract_text())

# writing code
##--Writing mode

from pypdf import PdfReader, PdfWriter

reader = PdfReader(r"C:\Users\MAHIPATHI\Downloads\sample.pdf")
writer = PdfWriter()

# Copy the first page from the reader into the writer
writer.add_page(reader.pages[0])

# Save the result to a new PDF file using 'wb'
with open(r"C:\Users\MAHIPATHI\Downloads\output.pdf", mode="wb") as output_file:
  writer.write(output_file)

