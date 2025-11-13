#camelCase
myVariableName = "John"
print(myVariableName)

#PascalCase
MyVariableName = "John"
print(MyVariableName)

#snake_case
my_variable_name = "John"
print(my_variable_name)

#Many Values to Multiple Variables
a,b,c = "flower", "fruit", "trees"
print(a)
print(b)
print(c)

#One Value to Multiple Variables
a = b = c = "fruit"
print(a)
print(b)
print(c)

#Output Variables
x = "Python is easy"
print(x)

# output multiple variables
x = "Python"
y = "is"
z = "easy"
print(x, y, z)

#+ operator to output multiple variables
x = "Python "
y = "is "
z = "easy"
print(x + y + z)

#Global Variables
x="easy"

def myfunc():
    print("python is" + x )

myfunc() 

#global keyword
def myfuc():
    global x
    x = "easy"
myfuc() 
print("python is" +  x )


