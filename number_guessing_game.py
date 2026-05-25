import random

#first level Instructions
print("First level instructions")
print("First level based on 1-25 numbers")
print("computer generate a random number between 1-25 and you have to guess the random number generate by computer")
print("In each level you have only 5 attempts to guess the correct number generate by computer")

attempts=5
i=1
user_input=input("Are you ready for playing Enter'S'= ")

if user_input=='S':
    print("Number is generating....")
    generate_num=random.randint(1,25)
    print("Good luck!Start guessing the number")
    #while i<=attempts:
    while attempts>0:
        user_num=int(input("Enter number="))
        if user_num>25:
            print("Please! guess in given range of level 1")
        elif user_num<generate_num:
            print("Too low.Try a higher number")    
        elif user_num>generate_num:
            print("Too high.Try a lower number")
                
        elif user_num==generate_num:
            print(f"Congratulations!Your guess is correct,The secret number is={generate_num}")
            print("Now you enter in level 2")
            break

        
        #i=i+1
        attempts=attempts-1  
        print(f"left attempts={attempts}")
    if attempts==0:
        print(f"The secret number is={generate_num}")


print("Level 2 is start...")   

print("Second level instructions")
print("Second level based on 25-50 numbers")
print("computer generate a random number between 25-50 and you have to guess the random number generate by computer")
print("In each level you have only 5 attempts to guess the correct number generate by computer")

attempts=5
j=1
user_input=input("Are you ready for playing  level 2 Enter 'S'= ")
if user_input=='S':
    print("Number is generating....")
    generate_num=random.randint(25,50)
    print(generate_num)
    print("Good luck!Start guessing the number")
    while j<=attempts:
        user_num=int(input("Enter number="))
        if user_num>50:
            print("Please! guess in given range of level 2")
        elif user_num>generate_num:
            print("Too high.Try a lower number")    
        elif user_num<generate_num:
            print("Too low.Try a higher number")   
        elif user_num==generate_num:
            print(f"Congratulations!Your guess is correct,The secret number is={generate_num}")
            break

            
        attempts=attempts-1  
        print(f"left attempts={attempts}")
    if attempts==0:
        print(f"The secret number is={generate_num}")
    
        


