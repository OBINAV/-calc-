
print("Choice : [MULTIPLICATION , ADDITION , SUBTRACTION / M , A , S]")
a=input("Enter your choice: ")
b=a.lower()
while True:    
    num1=int(input("enter first digit:"))
    num2=int(input("enter the second digit:"))
    if b in["multiplication","m"]:
        mult=num1*num2
        print("Answer:",mult)
        print("Visual represenation:")
        for i in range(1,mult+1):
            print("[] ",end="")
        break    
    elif b in["addition","a"]:
        add=num1+num2
        print("Answer:",add)
        print("Visual represenation:")
        for i in range(1,add+1):
            print("[] ",end="")   
        break
    elif b in["subtraction","s"]:
        if num1<num2:
            print("The number you have inputed will result in a -ve answer")
            print("please enter another value")
        else:
            sub=num1-num2
            print("Answer:",sub)
            print("Visual represenation:")
            for i in range(1,sub+1):
                print("[] ",end="")
            break
    else:
        print("Please enter valid choice. =)")
        
    
