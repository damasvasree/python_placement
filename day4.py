def d2():
    row=int(input())
    column=int(input())
    list=[]
    for i in range(row):
        r=[]
        for j in range(column):
               r.append(int(input()))

        list.append(r)

    print(list)
#d2()

def trans():
    row=int(input())
    column=int(input())
    list=[]
    for i in range(row):
        r=[]
        for j in range(column):
            r.append(int(input()))
        list.append(r)

    transpose=[]
    for i in range(column):
        r=[]
        for j in range(column):
            r.append(list[j][i])
        transpose.append(r)

    print(list)
    print(transpose)
trans()


