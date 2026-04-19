a = float(input("enter 1st number"))
b = float(input("enter 2nd number"))
c = float(input("enter 3rd number"))
if(a>b and a>c):
 print ("1st number is great")
elif(b>a and b>c):
 print ("2nd number is great")
elif (a>c and a==b):
 print ("ist and 2nd number is largest")
elif (a> b and a==c):
 print ("1st and 3rd number is largest")
elif (b>a and b==c):
 print ("2nd and 3rd number is largest")
else:
 print("3rd number is great")
 
