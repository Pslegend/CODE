while True:
    
    print("*"*43)
    print("_______________MAIN MENU___________________")
    print("*"*43)
    print('''1.Fibonacci series\n2.Lucas series\n3.Check for prime\n4.Palindrome\n5.Armstrong\n6.Table of a no\n7.Patterns\n8.Exit''')
    c=int(input("Enter your choice: "))
    
    import winsound
    winsound.PlaySound("path/to/sound.wav", winsound.SND_FILENAME)
    
    if c==1:
        x=int(input("enter the limit for Fibonacci series: "))
        a,b=1,0
        for i in range(x+1): # convenience for user
            c=a+b
            print(b) # error in the code, fixed by printing 'b' instead of 'a'
            a=b
            b=c
            
    elif c==2:
        n = int(input("Enter number of terms: "))
        a, b = 2, 1
        print("Lucas Series: ")
        for i in range(n):
                print(a, end=" ")
                a, b = b, a + b
        print()
        
    elif c==3:
        n=int(input("Enter a no: "))
        for i in range(2,n//2+1,1):
            if n%i==0:
                print(n,"is not prime")
                break
        else:
            print(n,"is prime")
            
    elif c==4:
        num = int(input("Enter a number: "))
        temp,rev = num,0
        while temp > 0:
            digit = temp % 10
            rev = rev * 10 + digit
            temp //= 10
        if num == rev:
            print(num, "is a palindrome number.")
        else:
            print(num, "is not a palindrome number.")
            
    elif c==5:
        num = int(input("Enter a number: "))
        temp = num
        order = len(str(num))  #length() for number of digits
        total = 0
        while temp > 0:
            digit = temp % 10
            total += digit ** order
            temp //= 10
        if num == total:
            print(num, "is an Armstrong number.")
        else:
            print(num, "is not an Armstrong number.")
            
    elif c==6:
        num = int(input("Enter a number: "))
        x=int(input("Enter the limit for the table of the number: "))
        print("Multiplication Table of", num)
        for i in range(1, x+1):
            print(str(num) + " x " + str(i) + " = " + str(num * i))
            
    elif c == 7:
        while True:
            print()
            print("_____________Patterns menu_________________")
            print()
            print('''1.Left-oriented Right Angled Triangle\n2.Inverted triangle\n3.Pyramid\n4.Right-oriented Right Angled Triangle\n5.Right‑oriented inverted triangle\n6.Exit''')
            pc=int(input("Enter your choice: "))
            if pc==1:
               n = int(input("Enter number of rows: "))
               for i in range(1, n + 1):
                print("*" * i)
            if pc==2:
                n = int(input("Enter number of rows: "))
                for i in range(n, 0, -1):
                    print("*" * i)
            if pc==3:
               n = int(input("Enter number of rows: "))
               for i in range(1, n + 1):
                    print(" " * (n - i) + "*" * (2 * i - 1))
            if pc==4:
                n = int(input("Enter number of rows: "))
                for i in range(1, n + 1):
                    print(" " * (n - i) + "*" * i)
            if pc==5:
                n = int(input("Enter number of rows: "))
                for i in range(n, 0, -1):
                    print(" " * (n - i) + "*" * i)
                    
            else:
                break
    ch=input("\nDo you want to continue?  Y or y  for yes : ")
    if ch not in 'Yy':
        break
    
print("Exited code.Thank you for using our application!")
Logo= """
             *******
            *      *
           *      *
          *******    #########
         **         #       ##
        **           ####    #
  #    **                #
   ######################
     **
    **
 
"""
print(Logo)
