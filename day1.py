def rec_carpet():
    l=int(input("Enter l"))
    b=int(input("Enter b"))
    length=(2*l)+(2*b)
    carpet=l*b
    print("Required length is ",length,"m")
    print("Required quality of carpet is ",carpet,"sqm") 
#rec_carpet()

def students():
    student=int(input("No of students: "))
    size=int(input("No of students in a team: "))
    team= student//size
    left=student%size
    print("The number of students in each team is",team,"and left out is",left)
#students()

def paperbag():
    w=int(input("No of copies of special edition:"))
    x=int(input("Cost of the paper: "))
    y=int(input("Cost of paper bag: "))
    profit=(w*x)-(w*y)-100
    print(profit)
paperbag()


