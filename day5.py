row = int(input("Enter the row: "))
col = int(input("Enter the column: "))
list = []
for i in range(row):
    r = []
    for j in range(col):
        r.append(int(input()))
    list.append(r)
    
print(list)

def matrix():
    
    row = int(input("Enter the row: "))
    col = int(input("Enter the column: "))
    list = []
    for i in range(row):
        r = []
    for j in range(col):
        r.append(int(input()))
    list.append(r)
    
print(list)

#matrix()

def matrix2():
    row=int(input("Enter row"))
    column=int(input("Enter coulmn"))
    arr = []

    for i in range(row):
        list=[]
        for j in range(column):
            list.append(int(input("Enter array")))
        arr.append(list)
        
    for i in range(row):
        for j in range(column):
            print(arr[i][j])
    print(arr)
#matrix2()

def matrix_add():
    row=int(input("Enter row: "))
    col=int(input("Enter col: "))

    list=[]
    for i in range(row):
        r=[]
        total = 0
        for j in range(col):
            value=int(input("Enter value: "))
            r.append(value)
            total += value
        list.append(r)
    print(list)
matrix_add()
