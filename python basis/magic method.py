"""Examples of common Python magic methods.

Magic methods have double underscores before and after their names.
Python calls them automatically for operations such as print(), len(), +, and ==.
"""


class Book:
    def __init__(self, title, pages):
        """Called automatically when a Book object is created."""
        self.title = title
        self.pages = pages

    def __str__(self):
        """Called by print(book)."""
        return f"{self.title} ({self.pages} pages)"

    def __len__(self):
        """Called by len(book)."""
        return self.pages

    def __add__(self, other):
        """Called when two Book objects are added with +."""
        return self.pages + other.pages

    def __eq__(self, other):
        """Called when two Book objects are compared with ==."""
        if not isinstance(other, Book):
            return NotImplemented
        return self.title == other.title and self.pages == other.pages


first_book = Book("Python Basics", 250)
second_book = Book("Python Advanced", 300)
same_book = Book("Python Basics", 250)

print(first_book)                  # __str__
print("Pages:", len(first_book))   # __len__
print("Total pages:", first_book + second_book)  # __add__
print("Same book:", first_book == same_book)      # __eq__
