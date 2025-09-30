import pyodbc
con = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=localhost\\SQLEXPRESS;"  
    "Database=library_db;"
    "Trusted_Connection=yes;"
)

cursor = con.cursor()


cursor.execute("""
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='books' AND xtype='U')
CREATE TABLE books (
    id INT IDENTITY(1,1) PRIMARY KEY,
    title VARCHAR(100),
    author VARCHAR(100),
    status VARCHAR(20) DEFAULT 'available'
)
""")
con.commit()

def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    cursor.execute("INSERT INTO books (title, author) VALUES (?, ?)", (title, author))
    con.commit()
    print(" Book added successfully!")

def view_books():
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    if not rows:
        print("📂 No books available.")
    else:
        for row in rows:
            print(row)

def issue_book():
    book_id = input("Enter Book ID to issue: ")
    cursor.execute("SELECT status FROM books WHERE id=?", (book_id,))
    result = cursor.fetchone()
    if result and result[0] == "available":
        cursor.execute("UPDATE books SET status='issued' WHERE id=?", (book_id,))
        con.commit()
        print(" Book issued successfully!")
    else:
        print(" Book not available!")

def submit_book():
    book_id = input("Enter Book ID to submit: ")
    cursor.execute("SELECT status FROM books WHERE id=?", (book_id,))
    result = cursor.fetchone()
    if result and result[0] == "issued":
        cursor.execute("UPDATE books SET status='available' WHERE id=?", (book_id,))
        con.commit()
        print(" Book submitted successfully!")
    else:
        print(" This book was not issued!")

def delete_book():
    book_id = input("Enter Book ID to delete: ")
    cursor.execute("DELETE FROM books WHERE id=?", (book_id,))
    con.commit()
    print(" Book deleted successfully!")

while True:
    print("\n====== Library Management System (SQL Server) ======")
    print("1. Add Book")
    print("2. View Books")
    print("3. Issue Book")
    print("4. Submit Book")
    print("5. Delete Book")
    print("6. Exit")
    
    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        issue_book()
    elif choice == "4":
        submit_book()
    elif choice == "5":
        delete_book()
    elif choice == "6":
        break
    else:
        print(" Invalid choice! Try again.")
