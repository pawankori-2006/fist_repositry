#Creating our functions using def keyword
# def hello_func():
#     print("Hello function")
# (hello_func())
# Executing a function
# def hello_fun():
#     return "Hello Function"
# print(hello_fun().upper())#Here by using .upper() it will give upper case letter 
# def hello_func(greeting,name='You'):
#     return'{},{}'.format(greeting,name)
# print(hello_func('Hi',name="PAWAN"))
# Postional keywords arguments
# def student(*args,**kwargs):
#     print(args)
#     print(kwargs)
# student('Math','Art',name='John',age=22)#Here args will give tuples and kwargs will give dictionaries
#Packing and unpacking
def student(*args,**kwargs):
    print(args)
    print(kwargs)
courses=['Math','Art']
info={'name':'John','age':22}
student(*courses,**info)