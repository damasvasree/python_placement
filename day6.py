def jagged_matrix():
    row=int(input("Enter the row"))
    list=[]
    for i in range(row):
        col=int(input("Enter the column: "))
        r=[]
        for j in range(col):
            r.append(int(input()))
        list.append(r)
    print(list)

#jagged_matrix()

def split_str():
    str = input("Enter the word: ")
    r = str.split(",")
    print(r)
#split_str()

def reverse1():
    word=input("Enter the word: ")
    r = reversed(word)
    print("".join(r))
#reverse1()

def askey_value():
    a=65
    b='a'
    print(ord(b))
    print(chr(a))
#askey_value()

def rev_slicing():
    word=input("Enter the word: ")
    print(word[::-1])
#rev_slicing()

def vowel():
    d=input("Enter the word: ")
    word=len(d.split())
    vowels = 0
    for i in d:
        if i in "aeiouAEIOU":
            vowels += 1
            print(i)
    print("Words count : ", word)
    print("Vowels count: ", vowels)
#vowel()

def logic_vowel():
    d=input("Enter the word: ")
    
    




