#TableAndTriangle.py


"""This program takes a number of rows and columns, and creates a rectangle
and a triangle based off the numbers."""



rows1 = int(input("Enter number of rows:"))
columns1 = int(input("Enter number of columns:"))

print()
if rows1 > 0:
    if rows1 <= 80:
        if columns1 > 0:
            if columns1 <= 80:
                print(f"The following rectangle has {rows1} rows and {columns1} columns: \n")
                for counter in range(rows1):
                    for counter2 in range(columns1):
                        print("*", end = "")
                    print()
                print()
                print(f"The following triangle has {rows1} rows: \n")
                for counter in range(rows1):
                    columns1 = rows1
                    for counter2 in range(columns1):
                        print("*", end = "")
                    rows1 -= 1
                    print()

            else:
                print("Number of columns must be less than or equal to 80.")
        else:
            print("Number of columns must be greater than zero.")
    else:
        print("Number of rows must be less than or equal to 80.")
else:
    print("Number of rows must be greater than zero.")












