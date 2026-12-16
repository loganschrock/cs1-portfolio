#CramersRule.py


"""This program will get 3 user entered equations and use Cramer's rule to 
find the solution of the system. It will return the solution to the user if 
there is one."""


def det3(matrix):
    det_a = matrix[0][0] * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix[2][1]) - matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0]) + matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0])
    return det_a

print("This program uses Cramer's Rule to solve a linear system.")
print("Enter each of 3 lineear equations as four integers separated by space.")
print("For example, x - 2y + 3z = 4 should be entered as 1 -2 3 4. \n")


row00, row01, row02, row03 = input("Enter equation 1:").split()
row10, row11, row12, row13 = input("Enter equation 2:").split()
row20, row21, row22, row23 = input("Enter equation 3:").split()

row00 = float(row00)
row01 = float(row01)
row02 = float(row02)
row03 = float(row03)
row10 = float(row10)
row11 = float(row11)
row12 = float(row12)
row13 = float(row13)
row20 = float(row20)
row21 = float(row21)
row22 = float(row22)
row23 = float(row23)

matrix1 = [[row00, row01, row02],
            [row10, row11, row12],
            [row20, row21, row22]]

matrix2 = [[row03,
            row13,
            row23]]

determ_of_A = det3(matrix1)

variable1 = [[row03, row01, row02],
             [row13, row11, row12],
             [row23, row21, row22]]
variable2 = [[row00, row03, row02],
             [row10, row13, row12],
             [row20, row23, row22]]
variable3 = [[row00, row01, row03],
             [row10, row11, row13],
             [row20, row21, row23]]

if determ_of_A == 0:
    print("\nThe system does not have a unique solution because the determinant is 0.")
else:
    
    x = det3(variable1) / determ_of_A
    y = det3(variable2) / determ_of_A
    z = det3(variable3) / determ_of_A


    solution = (x, y, z)
    print(f"\nThe system has unique solution {solution}")

