# Battle Game | Restaurant | Market | Library

# Library
books = []

class Books:
  def __init__(self, _title, _author, _year):
    # self.title, self.author, self.year - variable
    # _title, _author, _year - parameter
    self.title = _title
    self.author = _author
    self.year = _year
  
  # get method
  def showBook(self):
    return f"Title: {self.title}, Author: {self.author}, Year: {self.year}"

while True:
  print("Welcome to the books shop")
  print("1. Add book")
  print("2. Show book")
  print("3. Edit book")
  print("4. Delete book")
  print("5. Exit")
  choice = int(input("Enter your choice: "))
  if choice == 1:
    title = input("Enter the title: ")
    author = input("Enter the author: ")
    year = int(input("Enter the year: "))
    books.append(Books(title, author, year))
    print("Book added successfully")
  elif choice == 2:
    print("List of books")
    for (i, book) in enumerate(books):
      print(f"{i+1}. {book.showBook()}")
  elif choice == 5:
    break