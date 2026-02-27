import csv
import json

csv_file = input("Enter CSV file name (with .csv): ")
json_file = input("Enter output JSON file name (with .json): ")

try:
    with open(csv_file, mode='r', newline='') as file:
        csv_reader = csv.DictReader(file)
        data = list(csv_reader)

    with open(json_file, mode='w') as file:
        json.dump(data, file, indent=4)

    print("Conversion successful!")
    print(f"{json_file} created successfully.")

except FileNotFoundError:
    print("CSV file not found. Please check the file name.")
