import csv
class Book:
    def __init__(self,book_id,title,author,price,issue):
        self.book_id=book_id
        self.title=title
        self.author=author
        self.price=price
        self.issue=issue
class Library_management:
    def __init__(self):
        self.list=[]
        self.load_books()
    def load_books(self):
        with open("books.csv","r") as file:
            reader=csv.DictReader(file,delimiter="\t")
            for row in reader:
                book=Book(book_id=int(row["book_id"]),title=row["title"],author=row["author"],price=int(row["price"]),issue=row["issue"])
#row only read the rows
                self.list.append(book)
        #why not enough in add book because in add book it will only append new books and in load books it will automatically load 100 books already save
    def save_books(self):
        # print("save_books() is running")
        with open("books.csv","w",newline="") as file:
            writer=csv.writer(file,delimiter="\t")
            writer.writerow(["book_id", "title", "author", "price", "issue"])
            for i in self.list:
                writer.writerow([i.book_id,i.title,i.author,i.price,i.issue])
    def add_book(self):
        try:
            book_id=int(input("enter the book_id:"))
            for i in self.list:
                if i.book_id==book_id:
                    print("id alrady exist")
                    return
            title=input("enter the book title:")
            author=input("enter the book author:")
            price=int(input("enter the book price:"))
            issue="not issued"                      #because new book can't issue
            books=Book(book_id,title,author,price,issue)
            self.list.append(books)
            self.save_books()
            print("---------------")
        except ValueError:
            print("please enter the no only")
    def view_book(self):
        try:
            for i in self.list:
                print("book id is:",i.book_id)
                print("book title is:",i.title)
                print("book author is:",i.author)
                print("book price is:",i.price)
                print("book is issued or not:",i.issue)
                print("------------")
        except ValueError:
            print("enter no only")
    def search_book(self):
        try:
            id=int(input("enter the id:"))
            found=False
            for i in self.list:
                if id==i.book_id:
                    print("book id is:",i.book_id)
                    print("book title is:",i.title)
                    print("book author is:",i.author)
                    print("book price is:",i.price)
                    print("book issue or not:",i.issue)
                    found=True
                    break
                    print("------------")
            if not found:
                print("book is not present")
        except ValueError:
            print("enter no only")
    def update_book(self):
        try:
            id=int(input("enetr the id:"))
            found=False
            for i in self.list:
                if i.book_id==id:
                    i.title=input("enter the new title:")
                    i.author=input("enter the new author:")
                    i.price=int(input("enter the new price:"))
                    found=True
                    self.save_books()
                    break
                    print("--------------")
            if not found:
                print("id not found")
        except ValueError:
            print("enter the no only")
    def delete_book(self):
        try:
            id=int(input("enter the id:"))
            found=False
            for i in self.list:
                if id==i.book_id:
                    self.list.remove(i)
                    found=True
                    self.save_books()
                    break
                    print("-----------")
            if not found:
                print("id not found")
        except ValueError:
            print("id not found")
    def issue_book(self):
        try:
            id=int(input("eneter the id:"))
            found=False
            for i in self.list:
                if id==i.book_id:
                    found=True
                    if i.issue == "issued":
                        print("Book is already issued.")
                    else:
                        i.issue = "issued"
                        print("Book issued successfully.")
                    self.save_books()
                    break
                    print("-----------")
            if not found:
                print("id not found")
        except ValueError:
            print("enter the no only")
    def return_book(self):
        try:
            id=int(input("enter the id:"))
            found=False
            for i in self.list:
                if id==i.book_id:
                    found=True
                    if i.issue == "issued":
                        i.issue = "not issued"
                        print("Book returned successfully.")
                    else:
                        print("book is already in the library")
                    self.save_books()
                    break
        except ValueError:
            print("id not found")
data=Library_management()
while True:
    print("1.Add book")
    print("2.View book")
    print("3.search book")
    print("4.update book")
    print("5.delete book")
    print("6.isuue book")
    print("7.return book")
    print("8.exit")
    choice=int(input("enter the choice:"))
    if choice==1:
        data.add_book()
    elif choice==2:
        data.view_book()
    elif choice==3:
        data.search_book()
    elif choice==4:
        data.update_book()
    elif choice==5:
        data.delete_book()
    elif choice==6:
        data.issue_book()
    elif choice==7:
        data.return_book()
    elif choice==8:
        break