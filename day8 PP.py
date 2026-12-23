def pattern():
    n = int(input())

    for i in range(1, n+1):
        print(" " * (i-1), (n-(i-1)) * "*")

    print()
pattern()

def pattern1():
    
    n=int(input())

    for i in range(n):
        print("*" * n)
#pattern1()

def pattern2():

    n=int(input())

    for i in range(0,n):
        for j in range(0,i+1):
            print("*" ,end=" ")
        print()

def pattern3():
    n=int(input())

    for i in range(1,n+1):
        for j in range(0,i-1):
            print(" " ,end="")
        for k in range(0,(n-(i-1))):
            print("*" ,end="")
        print()
#pattern3()

def pattern4():
    n=int(input())

    for i in range(1,n+1):
        for j in range(0,n-i):
            print(" ",end="")
        for k in range(0,i):
            print("*",end="")
        print()
#pattern4()
def pattern5():

    n=int(input())

    for i in range(1,n+1):
        print("*" * i)
    for i in range(n-1,0,-1):
        print("*" * i)
    print()
#pattern5()
def pattern6():

    n=int(input())

    for i in range(n,0,-1):
        for j in range(1,i+1):
            print("*" ,end=" ")
        print()
#pattern6()

def pattern7():

    n=int(input())
    for i in range(n):
        print(" " * i, end="")
        print("*" *(n-i))
        
    for i in range(n-2,-1,-1):
        print(" " * i,end="")
        print("*" * (n-i))
    print()
#pattern7()
