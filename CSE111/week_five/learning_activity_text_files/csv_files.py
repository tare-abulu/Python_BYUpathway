import csv 

def main():
    with open("CSE111/week_five/hymns.csv") as csv_file:
        reader = csv.reader(csv_file)
        for row_list in reader:
            print(row_list)


if __name__ == "__main__":
    main()