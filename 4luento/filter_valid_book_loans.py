
import pandas as pd

# Luetaan CSV-tiedosto
my_book_loans = pd.read_csv("./bookloans.csv", delimiter=";")

print(f"Kirjalainoja {len(my_book_loans)}")

# Valitaan rivit, joissa molemmat päivämäärät löytyvät
my_valid_book_loans = my_book_loans.dropna(subset=["return_date", "loan_date"])

print(f"Valideja kirjalainoja {len(my_valid_book_loans)}")
