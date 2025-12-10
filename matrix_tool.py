import numpy as np

def input_matrix(n):
    print(f"\nEnter values for Matrix {n}:")
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    print("Enter matrix values row by row:")
    matrix = []
    for _ in range(rows):
        row = list(map(float, input().split()))
        matrix.append(row)
    return np.array(matrix)

def main():
    print("==== MATRIX OPERATIONS TOOL ====")

    while True:
        print("""
Choose an operation:
1. Matrix Addition
2. Matrix Subtraction
3. Matrix Multiplication
4. Matrix Transpose
5. Matrix Determinant
6. Exit
""")

        choice = input("Enter your choice: ")

        if choice in ['1', '2', '3']:
            A = input_matrix("A")
            B = input_matrix("B")

            if choice == '1':
                print("\nResult (A + B):\n", A + B)

            elif choice == '2':
                print("\nResult (A - B):\n", A - B)

            elif choice == '3':
                print("\nResult (A × B):\n", A @ B)

        elif choice == '4':
            A = input_matrix("A")
            print("\nTranspose of Matrix A:\n", A.T)

        elif choice == '5':
            A = input_matrix("A")
            if A.shape[0] == A.shape[1]:
                print("\nDeterminant of A:", np.linalg.det(A))
            else:
                print("\nDeterminant can only be calculated for square matrices!")

        elif choice == '6':
            print("Exiting tool...")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()


