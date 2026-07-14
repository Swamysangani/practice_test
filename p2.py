class Matrix:

    def __init__(self, data):
        self.data = data

    def add(self, other):
        result = []

        for i in range(len(self.data)):
            row = []
            for j in range(len(self.data[0])):
                row.append(self.data[i][j] + other.data[i][j])
            result.append(row)

        return result

    def multiply(self, other):
        result = []

        for i in range(len(self.data)):
            row = []
            for j in range(len(other.data[0])):
                total = 0
                for k in range(len(other.data)):
                    total += self.data[i][k] * other.data[k][j]
                row.append(total)
            result.append(row)

        return result


# Input Matrix 1
r1 = int(input("Enter rows of Matrix 1: "))
c1 = int(input("Enter columns of Matrix 1: "))

mat1 = []
print("Enter Matrix 1:")
for i in range(r1):
    row = list(map(int, input().split()))
    mat1.append(row)

# Input Matrix 2
r2 = int(input("Enter rows of Matrix 2: "))
c2 = int(input("Enter columns of Matrix 2: "))

mat2 = []
print("Enter Matrix 2:")
for i in range(r2):
    row = list(map(int, input().split()))
    mat2.append(row)

m1 = Matrix(mat1)
m2 = Matrix(mat2)

if r1 == r2 and c1 == c2:
    print("\nAddition:")
    for row in m1.add(m2):
        print(row)
else:
    print("\nAddition not possible.")

if c1 == r2:
    print("\nMultiplication:")
    for row in m1.multiply(m2):
        print(row)
else:
    print("\nMultiplication not possible.")