class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 0

    def read(self, pages_read):
        self.current_page += pages_read
        if self.current_page > self.pages:
            self.current_page = self.pages

    def get_status(self):
        if self.current_page == 0:
            return f"'{self.title}' by {self.author} is new and unread."
        elif self.current_page >= self.pages:
            return f"'{self.title}' by {self.author} is finished."
        else:
            return f"You are on page {self.current_page} of '{self.title}'."

# Inheritance: here, EBook is a type of Book
class EBook(Book):
    def __init__(self, title, author, pages, format):
        super().__init__(title, author, pages)
        self.format = format

    def get_status(self):
        # Override
        status = super().get_status()
        return f"({self.format}) {status}"


print("--- Assignment 1: Book and EBook ---")
my_book = Book("Percy Jackson and the lightning thieves", "Nancy Drew", 310)
print(my_book.get_status())
my_book.read(50)
print(my_book.get_status())
my_book.read(300)
print(my_book.get_status())

my_ebook = EBook("A Game of Thrones", "George Martin", 694, "EPUB")
print(my_ebook.get_status())
my_ebook.read(150)
print(my_ebook.get_status())
