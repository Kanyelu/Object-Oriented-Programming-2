class Library:
    def __init__(self ,books , name):
        self.books = books
        self.name = name
        self.lent ={}

    def display_books(self):
        print(f"Books in{self.name}")
        for books in self.books:
            print("-", books)
    def lend_book(self,user, book):
        if self.lent.get(book):
            print(f"Book already borrowed by {self.lent[book]}")      
        else:
            self.lent[book]=user
            print("Book borrowed successfully")

    def add_book(self, book):
        self.books.append(book)
        print("Book added")
    def return_book(self, book):
        self.lent.pop(book, None)
        print("Book returned")
library1 = Library(["Harry Potter","The Witcher","A song of ice and fire"], "BookMe")
while True:
    print("""
          1. Display Books
          2. Learn Book
          3. Add Book
          4. Return Book
          5. Exit  
"""

    )            

    choice = input("Enter Choice:")
    if choice == "1":
        library1.display_books()
    elif choice == "2":
        book = input("Book name:")
        user = input("Your name:")    
        library1.lend_book(user,book)
    elif choice =="3":
        book = input("Book name:")
        library1.add_book(book)
    elif choice =="4":
        book = input("Book name:")
        library1.return_book(book)
    elif choice =="5":
        break
    else:
        print("Invalid choice.")            
