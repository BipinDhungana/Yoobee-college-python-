## taskk  or can be done with sliced text... ## week 2 class 1 greeting by name 
 ## week 2 class 1 greeting by name 

# def greet():
#     full_name = input('Enter the full name ::')
#     splitted_text = full_name.split()
#     print(splitted_text)
#     first_name = splitted_text[0].capitalize()
#     last_name = splitted_text[1].capitalize()

#     print(f"Hello {first_name} {last_name} !! How are you ...")

# greet()



# students = ['ram', 'shyam', 'hari', 'krishna']
# print(students[-1])
# print(students[-3])


# squares = [1,2,3,4,5,6,6,7]
# print(squares[len(squares)-1])

# items =["ram", 20, 20.5 , True]
# print(items)



# items = []

# value = input("ENter the name ::")
# items.append(value)
# print(items)
# number = float(input("Enter a decimal placed value: "))
# print (round(number))



# def degreestofah(centigrades):
#     degress = (9/5)*centigrades +32
#     return degress

# done = degreestofah(22)
# print(done)



## trying string methods

# word = "Hello world !!"
# print(word.capitalize())
# print(word.lower())
# print(word.upper())
# print(word.find("world",0,5))
# print(word.startswith("world",6))
# print(word.split())
# print(word.format(name="alice", age =30))

 





    











# def highest_mark(marks):
#     return max(marks)

# marks = [20,100,70 ,80]
# print(highest_mark(marks))

# class cars:
#     def __init__(self, name, price, location):
#         self.name = name
#         self.price = price
#         self.location = location

#     def setName(self):
#         print(self.location)
#         print(self.location)

#     def anotherfunct(self, message, date):
#         print(f"The function is working with class {self.name} and a good {message} and a date {date}")

# cars1 = cars("Mazda", 20000, "Auckland")
# print(cars1.location)

# cars2 = cars("Audi", 20000000, "wellington")
# print(cars2.price)

# cars1.setName()
# cars1.anotherfunct("great day ", 28)


# ## python inheritance with parent and chhild class

# class Parent:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def printName(self):
#         print(f"The name of my parent is :{self.name} and his age is {self.age}")
# object1 = Parent('B', 43)
# object1.printName()


# class Child(Parent):
#     pass

# object2 = Child('I', 43)
# object2.printName()



class parent:
    def __init__(self, name, address):
        self.name = name 
        self.address = address
    def display(self):
        print(f"Name of parent is {self.name} and his address is {self.address}")
parent1 = parent("B", 'Kaski')
parent2 = parent("S", 'Pokhara')

parent1.display()
parent2.display()

class child(parent):
    pass

object1 = child('SD', 'pokhara kaski')
object1.display()





