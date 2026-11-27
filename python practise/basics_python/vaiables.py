#store multiple variables

name ="lokesh" 
print ("i am ",name)

age=22
print ( "my age is:",age)

salary=51000.87
print("my salary is :",salary)

print (f"my age is :{age}")

empolyee =False
if empolyee :
    print  ("i am empolyee")
else :
    print("not empolyee")



 # total price    
naveen=100
lokesh=200
karthi=40
total_amount=naveen + lokesh + karthi
print ("total amount:",total_amount)

#calculate rectangle area
lenth =15
width = 25 
area_of_retangle = lenth * width
print (f"area of rectangle is {area_of_retangle}")


# calclute empolyee salary 
basic_salary=20000
Ot=3000
pf=1500
total_salary =basic_salary+Ot-pf
print ("my salary is",total_salary)

# calculate total marks and percentage 

tamil = 50
english = 70
maths = 50
science = 80
social = 75
total_marks =  tamil + english + maths + science + social
print ("total marks =",total_marks)
percentage = total_marks/500*100
print ("percentage ", percentage)

# calculate total and discount  
phone = 55000
discount = 12
discount_amt =  phone * discount / 100 
final_price = phone - discount_amt
print ("discount amount",discount_amt)
print("final price ",final_price)

# calculate bmi 

weight = 80 
height = 1.73
bmi = weight / (height*height)
print ("bmi is",bmi)


# type casting 

name = "lokesh"
age = 20 
cgpa = 7.7 
male = True 

print(type(name))

print (type(age))

print(type(cgpa)) 

print (type(male))

age = float (age)
print (age)

cgpa = int (cgpa)
print (cgpa)