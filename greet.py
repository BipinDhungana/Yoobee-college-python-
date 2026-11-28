## taskk  or can be done with sliced text... ## week 2 class 1 greeting by name 

def greet():
    full_name = input('Enter the full name ::')
    splitted_text = full_name.split()
    print(splitted_text)
    first_name = splitted_text[0].capitalize()
    last_name = splitted_text[1].capitalize()

    print(f"Hello {first_name} {last_name} !! How are you ...")

greet()