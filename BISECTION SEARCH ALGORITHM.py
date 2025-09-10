print("-" * 50)
start = int(input("Enter the start value of Range :")) 
end = int(input("Enter the End value of Range :"))
mid = (start + end) // 2 
print("---------------- Guess number from ----------------","\n")

flag = True

while flag :
    print(f"is your secret num :{mid} ?" )
    guess = input("Press 'y' for correct \n Press 'h' if guess is  high \n Press 'l' if guess is low \n ")
    if guess == 'y':
        print(f"Done! , your secret is :{mid}")
        flag = False
    elif guess == 'h':
        start = mid
        mid =(start+end) // 2
    elif guess == 'l':
        end = mid
        mid =(start+end) // 2
    else :
        print("Invaild Choice , Try again!")    
    if mid == start :
        print("The guess Num is too low, Try again!")
        break 