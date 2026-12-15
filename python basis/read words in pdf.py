# # ---Get the 4th line and 6th letter from the first page of the PDF
from pypdf import PdfReader

with open(r"C:\Users\MAHIPATHI\Downloads\sample.pdf", mode="rb") as file:
  reader = PdfReader(file)

  # 1. Get the 1st page (index 0) and extract its text
  page_text = reader.pages[0].extract_text()

  # 2. Split the text into a list of individual lines
  lines = page_text.splitlines()

  # 3. Get the 4th line (index 3)
  fourth_line = lines[3]

  # 4. Split the line into words and get the 6th word (index 5)
  words = fourth_line.split()
  sixth_word = words[5]

  # 5. Get the 9th character (index 8)
  ninth_letter = fourth_line[8]

  print(f"4th line: '{fourth_line}'")
  print(f"6th word: '{sixth_word}'")
  print(f"9th letter: '{ninth_letter}'")
  print(lines)