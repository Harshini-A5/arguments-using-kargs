#variable length arguments
'''variable lenth arguments are automatically stores in tuple and we use *(star arguments)'''
'''def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6,7,8,9)
b=[3,4,5,6,7,8,9]
check(*b)
check(b)
c={4,6,8,10}
check(*c)
check(c)
d={"year":2026,"day":"friday"}
check(*d)
check(d)'''

'''def check1(*a):
    d=2#creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i)==int or type(i)==float:#iff type(i) in (int,float):
            d+=i
            print(d)
check1()
check1(2,3,4,5,6,7)
check1(2,3,4,5,6,2.3,4.2)
check1(1,2,3,4,3.4,2.3,"harshini",8j+9,True)'''

#kwargs(**)
'''default it takes a dictionary'''
'''def Details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a:
        print(a[i])
    for i in a:
        print(i,a[i])
    for i in a.keys():
        print(i)
    for i in a.values():
        print(i)
    for i in a.items():
        print(i)
Details()
d={"names":["harshi","hasini","padma"],"age":[20,17,40],"amount":[12.5,13.2,2.00]}
Details(**d)'''


#using * and ** in a single code
def final(*a,**b):
    d=1#creating a variable
    print(a)
    print(type(a))
    print(b)
    print(type(b))
    for i in a:
        d+=i
        print(d)
    for i,j in b.items():
        print("key is :",i)
        print("value is:",j)

final()
data=(2,3,4,5,6,7,8,9)
final(*data)
d={"names":["harshi","hasini","padma"],"age":[20,17,40],"amount":[12.5,13.2,2.00]}
final(**d)
c=(2,3,4,5,6,2.3,4.2)
final(*d1,**d2,*c)#error-iterable unpacking follows keyword unpacking


