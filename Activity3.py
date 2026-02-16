valid = False
while not valid:  #using nested while loops
    try:
        n=int(input("Enter any number: "))
        #enter a even number
        while n%2==0:
            print("bye")
        valid=True
    except ValueError:
        print("Invalid")