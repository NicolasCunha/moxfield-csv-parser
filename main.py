import csv
import sys
import re

def remove_letters(s):
    return re.sub(r"[^0-9]", "", s)

def remove_double_quotes(input):
    return input.replace("\"", "")

def main():

    # Check if there is a file argument

    if not sys.argv or len(sys.argv) == 1:
        print("Not enough arguments. Inform the CSV file name.")
        return

    filename = sys.argv[1]

    print(f"Parsing CSV file: {filename}")

    mtg_print_content = ''

    with open(filename, newline='') as csvfile:
        csvreader = csv.reader(csvfile, delimiter=',')
        # Skip first line
        next(csvreader)
        for row in csvreader:
            # 0 Quantity
            # 2 Name
            # 3 Edition
            # 9 Collection Number
            qty = remove_double_quotes(row[0])
            name = remove_double_quotes(row[2])
            edition = remove_double_quotes(row[3])
            collection_number = remove_double_quotes(row[9])
            # If collection number contain letters, remove them
            collection_number = remove_letters(collection_number)
            mtg_print_line = f"{qty}x {name} ({edition.upper()}) {collection_number}"
            mtg_print_content += mtg_print_line + "\n"
    
    with open("output.txt", "w") as file:
        file.write(mtg_print_content)

if __name__ == "__main__":
    main()

