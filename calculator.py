


try:
    
     a=int(input("enter first number:"))
     b=int(input("enter second number:"))
        
     print("what operation you want to perform: press+ for add,\npress- for sub\n press/ for division \npress* for multiplication")

     o=input("enter opreation:")
     match o:
         case "+":
            print(f"the result is{a+b}")
         case"-":
            print(f"the result is{a-b}")
         case"/":
            print(f"the result is{a/b}")
         case"*":
            print(f"the result is{a*b}")
         case "default":
            print("there was an error in your operation")
     
    

        
except Exception as e:
    print("enter a valid value of a and b")
