def add_3d_arrays(arr1,arr2):
    return [[[arr1[i][j][k]+arr2[j][j][k]
              for k in range(len(arr1[i][j]))]
              for j in range(len(arr1[i]))]
              for i in range(len(arr1))]

layers=int(input("Enter number of layers: "))
rows=int(input("Enter number of rows: "))
cols=int(input("Enter number of columns: "))

arr1=[[[int(input()) for k in range(cols)]
       for j in range(rows)]
       for i in range(layers)]

arr2=[[[int(input()) for k in range(cols)]
       for j in range(rows)]
       for i in range(layers)]

result=add_3d_arrays(arr1,arr2)

print("\nResult: ")
for layer in result:
    print(layer)