class Book:

    def __init__(self, title, author, available):
        self.title = title
        self.author = author
        self.available = available

    def borrow_book(self):
        if self.available:
            self.available = False
            print(f'"{self.title}" by {self.author} has been borrowed.')
        else:
            print(f'"{self.title}" by {self.author} is already borrowed.')

    def return_book(self):
        if not self.available:
            self.available = True
            print(f'"{self.title}" by {self.author} has been returned.')
        else:
            print(f'"{self.title}" by {self.author} is already available.')

    def display_information(self):
        status = "Yes" if self.available else "No"

        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Available: {status}")
        print("-" * 30)


# Create three book objects
b1 = Book("Thor", "Milo", True)
b2 = Book("Bhoz", "Nun", False)
b3 = Book("Mono", "Besti", True)

# Display initial information
b1.display_information()
b2.display_information()
b3.display_information()

# Borrow and return books
b1.borrow_book()
b1.display_information()

b2.return_book()
b2.display_information()