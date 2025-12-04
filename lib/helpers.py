# helps style the console output
from tabulate import tabulate
# function to print a header
def print_header(title):
    print("\n" + "=" * len(title))
    print(title)
    print("=" * len(title) + "\n")
# function to display records in a table format
def display_table(rows, headers):
    if not rows:
        print("No records found.\n")
        return
    print(tabulate(rows, headers=headers, tablefmt="fancy_grid"))
    print("\n")
