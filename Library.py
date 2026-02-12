import sqlite3
import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta

class LibraryDB:
    def __init__(self, db_name="library.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT UNIQUE,
                author TEXT,
                available INTEGER
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE,
                role TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS borrowings (
                user_id INTEGER,
                book_id INTEGER,
                borrow_date TEXT,
                return_date TEXT,
                FOREIGN KEY(user_id) REFERENCES users(id),
                FOREIGN KEY(book_id) REFERENCES books(id)
            )
        ''')
        self.conn.commit()

    def add_book(self, title, author):
        cursor = self.conn.cursor()
        try:
            cursor.execute("INSERT INTO books (title, author, available) VALUES (?, ?, 1)", (title, author))
            self.conn.commit()
            print(f"Added book: {title}")
        except sqlite3.IntegrityError:
            print("Book already exists.")

    def get_books(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT title, author, available FROM books")
        return cursor.fetchall()

    def update_book_availability(self, title, is_available):
        cursor = self.conn.cursor()
        cursor.execute("UPDATE books SET available = ? WHERE title = ?", (1 if is_available else 0, title))
        self.conn.commit()

class Library:
    def __init__(self):
        self.db = LibraryDB()

    def add_book(self, title, author):
        self.db.add_book(title, author)

    def display_books(self):
        books = self.db.get_books()
        print("\nLibrary Collection:")
        for title, author, available in books:
            status = "Available" if available else "Not Available"
            print(f"{title} by {author} - {status}")

    def borrow_book(self, user, title):
        cursor = self.db.conn.cursor()

        # Check if book exists and is available
        cursor.execute("SELECT id, available FROM books WHERE title = ?", (title,))
        book = cursor.fetchone()
        if not book or not book[1]:
            return f"'{title}' is not available."

        # Get user ID
        cursor.execute("SELECT id FROM users WHERE name = ?", (user.name,))
        user_id = cursor.fetchone()
        if not user_id:
            return "User not found."

        book_id = book[0]
        borrow_date = datetime.now().strftime("%Y-%m-%d")
        return_date = (datetime.now() + timedelta(days=7 if isinstance(user, Student) else 14)).strftime("%Y-%m-%d")

        cursor.execute("INSERT INTO borrowings (user_id, book_id, borrow_date, return_date) VALUES (?, ?, ?, ?)",
                       (user_id[0], book_id, borrow_date, return_date))
        self.db.update_book_availability(title, False)
        self.db.conn.commit()

        return f"You borrowed '{title}'"

    def return_book(self, user, title):
        cursor = self.db.conn.cursor()

        # Get book ID
        cursor.execute("SELECT id FROM books WHERE title = ?", (title,))
        book = cursor.fetchone()
        if not book:
            return f"'{title}' not found in library."

        book_id = book[0]

        # Get user ID and borrow details
        cursor.execute("SELECT user_id, return_date FROM borrowings WHERE book_id = ?", (book_id,))
        borrowing = cursor.fetchone()
        if not borrowing:
            return f"You haven't borrowed '{title}'."

        user_id, return_date = borrowing
        return_date = datetime.strptime(return_date, "%Y-%m-%d")
        fine = max((datetime.now() - return_date).days * 5, 0)

        # Remove borrowing record and update book availability
        cursor.execute("DELETE FROM borrowings WHERE book_id = ?", (book_id,))
        self.db.update_book_availability(title, True)
        self.db.conn.commit()

        return f"You returned '{title}'" + (f" with a fine of Rs. {fine}" if fine > 0 else "")
    
class User:
    def __init__(self, name, role):
        self.name = name
        self.role = role

class Student(User):
    def __init__(self, name):
        super().__init__(name, "Student")

class Staff(User):
    def __init__(self, name):
        super().__init__(name, "Staff")


class LibraryApp:
    def __init__(self, root):
        self.library = Library()
        self.user = Student("Alice")  # Default user

        # Add default books
        self.library.add_book("Python Crash Course", "Eric Matthes")
        self.library.add_book("Artificial Intelligence", "Stuart Russell")
        self.library.add_book("Machine Learning", "Tom Mitchell")

        self.root = root
        self.root.title("Library Management System")

        self.label = tk.Label(root, text="Library Management", font=("Arial", 16))
        self.label.pack()

        self.book_listbox = tk.Listbox(root, width=50, height=10)
        self.book_listbox.pack()
        self.refresh_book_list()

        self.borrow_entry = tk.Entry(root, width=30)
        self.borrow_entry.pack()
        self.borrow_button = tk.Button(root, text="Borrow Book", command=self.borrow_book)
        self.borrow_button.pack()

        self.return_entry = tk.Entry(root, width=30)
        self.return_entry.pack()
        self.return_button = tk.Button(root, text="Return Book", command=self.return_book)
        self.return_button.pack()

    def refresh_book_list(self):
        self.book_listbox.delete(0, tk.END)
        for title, author, available in self.library.db.get_books():
            status = "Available" if available else "Not Available"
            self.book_listbox.insert(tk.END, f"{title} by {author} - {status}")

    def borrow_book(self):
        title = self.borrow_entry.get()
        message = self.library.borrow_book(self.user, title)
        self.refresh_book_list()
        messagebox.showinfo("Info", message)

    def return_book(self):
        title = self.return_entry.get()
        message = self.library.return_book(self.user, title)
        self.refresh_book_list()
        messagebox.showinfo("Info", message)

if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()