def create_book_catalog(borrowed_books):
    catalog = {}
    for title,isbn, name in borrowed_books:
        catalog[isbn] = title
    return catalog

def audit_returns(catalog, returned_isbns):
    overdue_books = set()
    unknown_returns = set()

    for isbn in catalog:
        if isbn not in returned_isbns:
            overdue_books.add(isbn)

    for isbn in returned_isbns:
        if isbn not in catalog:
            unknown_returns.add(isbn)

    return overdue_books, unknown_returns
def format_overdue_report(catalog, overdue_isbns):
    report = []
    for isbn in overdue_isbns:
        report.append(f"MISSING: {catalog[isbn]} (ISBN: {isbn})")

    return report
borrowed = [(1001, "The Great Gatsby", "John"),(1002, "1984", "Sarah"),(1003, "Python 101", "Mike")]

returned = [1003, 1001, 9999]
catalog = create_book_catalog(borrowed)
overdue, unknown = audit_returns(catalog, returned)
report = format_overdue_report(catalog, overdue)
print("Overdue ISBNs:", overdue)
print("Unknown Returns:", unknown)
print("Overdue Report:")
for line in report:
 print(line)