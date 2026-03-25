#functions
'''a=10
b=20
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''

'''a=100
b=200
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''

'''a=1000
b=2000
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''

#functions syntax
'''def calculate(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''

'''def calculate(a,b):
    print("the division is",a//b)
    print("the modules is",a%b)
    print("the power is",a**b)
calculate(10,20)
calculate(4,5)
calculate(2,6)'''

'''def add(a,b):
    print(a+b)
add(6,8)'''

'''def add():
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)
add()'''

'''while True:
    def fullname():
        fname=input("first name")
        lname=input("last name")
        print((fname+" "+lname).title())
    fullname()'''

#print v/s return
'''def mul(a,b):
    print(a*b)
mul(4,5)'''

'''def mul(a,b):
    return a*b
print(mul(6,3))'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
cal(2,4)'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c,d,e
print(cal(3,5))'''

#split bill
'''def splitbill():
    a=int(input("enter the totel no.of friends"))
    b=int(input("enter the amount"))
    print("perhead is",b//a)
splitbill()'''

'''def splitbill():
    a=int(input("enter the totel no.of friends"))
    b=int(input("enter the amount"))
    c=b//a
    print("bill is ",format(c))
    print(f"bill is {c}")
splitbill()'''

'''def splitbill():
    a=int(input("enter the totel no.of friends"))
    b=int(input("enter the amount"))
    print("bill is {}".format(b//a))
    print(f"bill is {b//a}")
splitbill()'''


#add,sub,mul
'''while True:
    def cal():
        a=int(input("a value"))
        b=int(input("b value"))
        option=int(input(choose the option
                                1.add
                                2.sub
                                3.mul))
        if option==1:
            print(a+b)
        elif option==2:
            print(a-b)
        elif option==3:
            print(a*b)
        else:
            print("invalid option")
    cal()'''

'''def add():
    print(a+b)
def sub():
    print(a-b)
def mul():
    print(a*b)
while True:
    a=int(input("a value"))
    b=int(input("b value"))
    option=int(input(choose the option
                             1.add
                             2.sub
                             3.mul))
    if option==1:
        add()
    elif option==2:
        sub()
    elif option==3:
        mul()'''

#attendence tracker
'''students=int(input("enter the no.of students"))
count=0

for i in range(1,students+1):
    status=input("student status P/A")
    if status=="p":
        count+=1
absent_count=students-count

print("attendence summary")
print("..................")
print("tatal students",students)
print("presnties count",count)
print("absent count",absent_count)'''

#fee structure
'''coursefee=int(input("enter the course fee"))
hostelfee=int(input("enter the hostel fee"))
total_fee=coursefee+hostelfee
print("course fee",coursefee)
print("hostel fee",hostelfee)
print("total fee",total_fee)'''

#multiplication table
num=int(input("enter the num"))
for i in range(1,21):
    print(num,"x",i,"=",num*i)
                     
     






























    


