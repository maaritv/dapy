import pandas as pd



def is_valid_book_loan(book_loan: pd.Series) -> bool:
    return (book_loan["loan_date"] < book_loan["return_date"])


def get_valid_book_loans_a(book_loans: pd.DataFrame) -> pd.DataFrame:
    print(f"Kirjalainoja {len(book_loans)}")
    valid_book_loans = book_loans[
        book_loans.apply(is_valid_book_loan, axis=1)
    ].copy()

    return valid_book_loans

def get_valid_book_loans_b(book_loans: pd.DataFrame) -> pd.DataFrame:
    print(f"Kirjalainoja {len(book_loans)}")

    loan_dates = book_loans["loan_date"]
    return_dates = book_loans["return_date"]

    mask = (~return_dates.isna()) & (loan_dates < return_dates)
    return book_loans.loc[mask].copy()


bookloans = pd.read_csv(
    "bookloans.csv",
    sep=";",
    parse_dates=["loan_date", "return_date"],
)

bookloans = bookloans.sort_values("return_date")

valid_bookloans = get_valid_book_loans_a(bookloans)
#sorted_bookloans = bookloans.sort_values("loan_date")
print(f"{len(valid_bookloans)} bookloans were valid")

print(f"Järjestetty lista {bookloans}")

