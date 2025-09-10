# ===================== Comparsion ==========
# >, < ,<= ,>= ,!= ,== -> return True,False 
print(4>3,"\n")
print(4 != 4)

# ===================== Logic Operators ==========
# all logic gates
# Syntax -> and , or ,not  -> return bool

d = 3 # Global Var
print(not 0) #*  -> return True
print(not 3) #*  -> return False

# ===================== If Conditional Statements ==========

# X = int(input("Enter the num 1 :"))
# Y = int(input("Enter the num 2 :"))
# Z = int(input("Enter the num 3 :"))
# # if X%2 == 0 :
#    print("Even") 
#    if X%3 == 0:
#     print("Divisble by 3 & 2 ")
#    else :
#          print("Divisble by 2")
   
# elif X%3 == 0 :   #? مش هيتنفذ لو if صح 
#    print("Divisble by 3 only","\n") 

# ------------------- program to find min 

# if X<Y and X<Z :
#     print("Min : %d"%(X))
# elif Y < Z :
#      print("Min : %d"%(Y))
# else :
#     print("Min : %d"%(Z))
     
# print("-------- Done ! -------")   

# ===================== While() ==========
n=0
while (n<5):
    n +=1
    print(n)

print(80 * "-")
# ===================== For Loop ==========
n =8
for i in range(n):  # starts from 0 t0 n-1
    print(i)
print(80 * "-")

n =12
for i in range(7,n):  # starts from 7 to n-1
    print(i)

print(80 * "-")

for i in range(2,11,3):  # starts from 2 to 10 with step 3
    print(i)

print(80 * "-")
__sum = 0 
for i in range(5,11,2):
    if __sum == 0:
        break
    __sum += i  # break befor adding
  
print(__sum)    

print(80 * "-")

s = "Moamen Ahmed "
for i in s :  # loop at object  
    print(i)
# ===================== Functions ==========
def  print__ ():  # 1- No input No Return
    print("Moamen Ahmed") 


print__() # Call Fn

def  print__ (A,B):  # 2- Pass input No Return
    print(A + B) 

print__(50,6) # Call Fn

def  PI ():  # 3- No input ,Return Value
    return 3.14
 
circ = 2 * PI() * 7  # Call Fn
print(circ)

def  print_Sum (A,B):  # 4- Pass input and Return
    return(A + B)%2 == 0 # Bool in print

F = print(print_Sum(50,7)) # Call Fn with Var

# ===================== Var_Scope ==========
a = 8
def Fun():
    
    # a += 1    #! No Local var for this operation ->!Error
    print(a) #? but Global Var print عادي
    
Fun()

a = 8
def Fun(t):

    t += a  # operation between Local and Global
    print(t)
Fun(a)

# ================== Python Collection  ========
# ----------------------- Tuples ---------------
# [1] Tuple items are enclosed in Parentheses () or without it 
# [2] Tuple are ordered to use index to access item
# [3] Tuple Are immutable -> we cannot Add or delete (not Modified)
# [4] Tuple Can have different data types 
# 

T =  (4 , 3.33 , 2, "Moamen",True) 

T = 4 , 3.33 , 2, "Moamen",True 

print(T[2])

# We can use Tuple to Swap()
x =3 ; y = 6
print(x,y)
(x,y)=(y,x) # Swap By Refrence 
print(x,y)

# We can use Tuple to Return Multiple Data From fun
def Div(x,y):
    t = x/y
    u = x%y
    return (t,u)
print(Div(y,x))

# ---------------------- Lists ----------------------
# [1] List Items Are Enclosed in square brackets []
# [2] list Are Ordered , To use Index To access Items
# [3] List Are Mutable -> Add, Delete,Edit (Modified)
# [4] List Can Have Different Data Types
# [5] List has No Unique Item

L = [3,4,5,8,8,78]
L[1] = 9
L.append("Goood!")
print(L.pop(6)) # and delete "Goood!" 
print(L)



# del(list_var[index]) -> Remove the index element
L = [11,45,4,5,8,6]
del(L[0])
print(L)

# list(str_var) -> Convert Str char to List
# split ()
S = "Microsoft is a evil"
print(list(S)) 

O = S.split()
print(' '.join(O))


# sorted() -> Ascending list and dont mutable it 
P =[213,212,5321,4214,21,2,4]  # must same Datatype
print(sorted(P))

P =["masd","Ahmed","Mazen","Maser"]  # must same Datatype
print(sorted(P))  #-> sorted return list
                  # -> sort return None  

# +++++++++++++++++ Lists in memory ++++++++++
l1 = [1,2,3,4,5,6] # two pointers to diffrent Var 
l2 = [1,2,3,4,5,6]  
l1[2] ="Ahmed"
print(l2)

l4 = l1[:] # Cloning List  (Shallow copy) 
l1[4] = "ALI"
print(l4)


#----------------------
l3 = l2 #Alias
l2 [3] ="Moamen"
print(l3)

#----------------------
l1 = [1,2,3,4,5,6] # two pointers to diffrent Var 
l2 = [3,4]


def Remove(l1,l2):
    for R in l1 :
        if R in l2 :
            l1.remove(R) # remove change for index 

Remove(l1,l2)
print(l1)


def Remove(l1,l2):
    L1_copy = l1[:] # we use shallow because it does not change 
    for R in L1_copy :
        if R in l2 :
            l1.remove(R) # remove change for index 

Remove(l1,l2)
print(l1)


# ----------------------- Dictionary -----------------------
# [1]  Dict items are enclosed in curly Brakets {}
# [2] Dict Syntax  Key : Value
# [3] Dict Key must be Immutable -> (Num,string,Tuple) List not Allowed
# [4] Dict Value have any data types
# [5] Dict Key need to be Unique -> if repeated the last key value will happened
# [6] Dict Not arranged as index -> you can access by Nameof_Dict ["Name of Key"]

dic ={
    "Moamen" : 'A+' ,
    "Ahmed"  : 'D' ,
    "Mazen"  : 'B+'

}

dic["Mohaned"] = 'B-'
print(dic)

# -> to delete key from dict  Syntax-> del[dic["Key"]]  key No value 

del[dic["Mazen"]]
print(dic)

# =====================================
dic ={
    "Moamen" : 'A+' ,
    "Ahmed"  : 'D' ,
    "Mazen"  : 'B+'

}

dic["Mohaned"] = 'B-'
for K in dic :
    print(K + ':' + dic[K])
# ===========================
dic1 ={
    "Moamen" : 'A+' ,
    "Ahmed"  : 'D' ,
    "Mazen"  : 'B+'

}

print(dic1.get("Ali")) # return None if Key not exsist
n = +1
print(dic1.get("Ali",n)) # return n if Key not exsist
