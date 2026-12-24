"""def pattern():
    n=int(input())
    for i in range(1, n+1):
        for j in range(1, n+1):
            if i == 1 or i == n or j == 1 or j == n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
#pattern()

def pattern2():
    num=int(input())
    for i in range(0,num):
        for j in range(0,num):
            if(i==j):
                print("#",end=" ")
            elif(i+j==num-1):
                print("#",end=" ")
            elif(i==0 or j==0 or i==num-1 or j==num-1):
                print("*",end=" ")
                
            else:
                print(" ",end=" ")
        print()
#pattern2()

def sum(a,b):
    add = a+b
    print(add)
#sum(10,20)

def sum1():
    a=int(input())
    b=int(input())
    print(a+b)
#sum1()

def sum2():
    a=int(input())
    b=int(input())
    return(a+b)
#r=sum2()
#print(r)

def sum3(a,b):
    add=a+b
    return(a+b)
#r=sum3(10,20)
#print(r)

def neon_num():
    n=int(input())
    sq=n*n
    a=sq%10
    b=sq//10
    total=a+b
    if(n==total):
        return("Neon number")
    else:
        return("Not a neon number")
#r=neon()
#print(r)

def keyword_arg(a,b):
    result=a+b
    print(result)
#keyword_arg(10,20)"""

def multi_arg(*args):
    print(sum(args))
    
#multi_arg(10,20,30,40)

def duplicate(*args):
    for i in args:
        if (args.count(i) > 1):
            print(i)

duplicate(10,20,30,40,40)
    
    
