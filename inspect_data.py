import csv
from pathlib import Path


csv_path = Path(__file__).with_name("diamonds.csv")

with csv_path.open("r", encoding="utf-8", newline="") as file:
    reader = csv.reader(file)
    column_names = next(reader)
    rows = list(reader)

print(f"데이터 행 개수: {len(rows)}")
print("열 이름:")
print(column_names)
print("처음 3개 행:")
for row in rows[:3]:
    print(row)
