import csv

data = [
    ["Name", "Role", "Notes"],
    ["Alice", "Engineer", "Works on API migration"],
    ["Bob", "Designer", "First line\nsecond line"]
]

with open(r"C:\Users\MAHIPATHI\Downloads\employee.tsv", mode="w",newline="", encoding="utf-8") as file:
  writer = csv.writer(file, delimiter="\t")
  writer.writerows(data)

with open(r"C:\Users\MAHIPATHI\Downloads\employee.tsv", mode="r",newline="", encoding="utf-8") as file:
    reader=csv.reader(file, delimiter="\t")
    for row in reader:
       print(row)