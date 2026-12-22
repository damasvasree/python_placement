def password_check():
    pw = input("Enter password: ")
    
    upper = 0
    lower = 0
    digit = 0
    special = 0

    for i in pw:
        if i.isupper():
            upper += 1
        elif i.islower():
             lower += 1
        elif i.isdigit():
             digit += 1
        else:
         special += 1

    if len(pw) < 8:
        print("Password must contain 8 characters")

    if upper == 0:
        print("Uppercase letter is missing")

    if lower == 0:
        print("Lowercase letter is missing")
    
    if digit == 0:
        print("Number is missing")

    if special == 0:
        print("Special character is missing")

    if len(pw) >= 8 and upper >= 1 and lower >= 1 and digit >= 1 and special >= 1:
        print("Valid Password!")
    else:
        print("Invalid Password!")
#password_check()

def set_fn():

    list=[10,20,30]
    list1=[20,30,40]
    print(list+list1)
    
    a=set(list)
    b=set(list1)
    print(a,b)

    print(a.union(b))
    print(a.intersection(b))
#set_fn()

def dictionary_update():
    str={"name":"damasvasree","age":20}
    print(str)
    str["age"]=30
    print(str)

#dictionary_update()

def dictionary_add():   
    str={}

    d=int(input())
    for i in range(d):
        key=input()
        value=input()
        str[key]=value
    print(str)
    
#dictionary_add()
    
def pattern1():
    n=int(input())
    for i in range(n):
        for j in range(n):
            print("*", end = " ")
        print()
#pattern1()

def pattern2():
    n=int(input())
    for i in range(1,n + 1):
        for j in range(1,i + 1):
            print("*", end = " ")
        print()
        
#pattern2()

def pattern3():
    n=int(input())
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(i, end = " ")
        print()
#pattern3()

        

     
