## A simple book mgmt system

list_of_books = [
    { "title": "Harry potter", "author": "Selena"},
    { "title": "Harry damn", "author": "lea"}
]


def adding_book():
   ## taking datas from useer
 book = input("Enter the title for the book ::").strip()
 author = input("Enter the author for the book ::").strip()

    ## Checking, adding the book if its not available
 for books in list_of_books:
    if books['title'].lower() == book.lower():
        print(f"This book is already available !!!")
        break
 else:
      list_of_books.append({"title":book, "author":author})
      print(f"Book added succesfully {book} by {author}")


## deleting the data of the books if the book is already available
def deleting_book():
    book_to_remove = input("Enter the book name you want to remove ::").strip()

    for books in list_of_books:
     if books['title'].lower() == book_to_remove.lower():
        list_of_books.remove(books)
        print(f"The {books['title'] } was successfully removed !!")
        break
    else:
     print("Book not Found !!")

print(list_of_books)


## searching a book for the list of books
def searching_book():
 search_book = input("Enter the book to search :: ")

 for list in list_of_books:
    if list['title'].lower() == search_book.lower():
        print(f"The book is found:{list['title']} ")
        break
 else:
     print(f"There is no such, book Book not found !!!")

try:
   choice = int(input("Choose what you want to perform ::"))

   if choice == 1:
      adding_book()
   elif choice == 2:
      deleting_book()
   elif choice == 3:
      searching_book()
   else:
      print("Please Enter range between ( 1-3 )")
except ValueError:
   print("Invalid Input please enter a valid Input !!")
      
      
      


