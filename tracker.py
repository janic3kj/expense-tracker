import csv
import os

def add_expense():
    date = input("Date (MM-DD-YYYY): ")
    category = input("Category: ")
    amount = input("Amount: ")

    file_exists = os.path.exists("expenses.csv")

    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Date", "Category", "Amount"])
        writer.writerow([date, category, amount])

add_expense()