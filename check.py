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



def highest_mark(marks):
    return max(marks)

marks = [20,100,70 ,80]
print(highest_mark(marks))

class cars:
    def __init__(self, name, price, location):
        self.name = name
        self.price = price
        self.location = location

    def setName(self):
        print(self.location)
        print(self.location)

    def anotherfunct(self, message, date):
        print(f"The function is working with class {self.name} and a good {message} and a date {date}")

cars1 = cars("Mazda", 20000, "Auckland")
print(cars1.location)

cars2 = cars("Audi", 20000000, "wellington")
print(cars2.price)

cars1.setName()
cars1.anotherfunct("great day ", 28)


