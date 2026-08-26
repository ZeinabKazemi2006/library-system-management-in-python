from bookManager import BookManager
from userManager import UserManager
from reservation import Reservation
from enums import BookStatus, UserRole, MembershipLevel
from datetime import datetime

# ========== مقداردهی اولیه ==========
BookManager.load_books_from_json()  # بارگذاری اولیه کتاب‌ها
UserManager.load_users_from_json()  # بارگذاری کاربران
BookManager.load_list_reserve_of_book_from_json()  #بارگزاری  لیست رزرو های هر کتاب 
BookManager.load_trans_from_json()  # بارگذاری تراکنش‌ها

# ========== متغیر گلوبال ==========
current_user = None
running = True  # برای کنترل خروج از برنامه

# ========== توابع منو ==========
def main_menu():
    while True:
        print("\n📚 Library Management System")
        print("1. Login")
        print("2. Register")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            login()
            if current_user:
                user_menu()
        elif choice == "2":
            register()
        elif choice == "3":
            global running
            running = False
            print("👋 Goodbye!")
            return  # فقط از main_menu خارج می‌شود
        else:
            print("❌ Invalid choice. Please try again.")

def user_menu():
    global current_user

    if current_user.role == UserRole.MEMBER:
        member_menu()
    elif current_user.role == UserRole.LIBRARIAN:
        librarian_menu()
    elif current_user.role == UserRole.MANAGER:
        admin_menu()

def member_menu():
    global current_user
    while True:
        print(f"\n👤 Welcome {current_user.fullname}!")
        print("1. Show All Books")
        print("2. Search Books")
        print("3. Reserve Book")
        print("4. Renew Book")
        print("5. Show My Books")
        print("6. Show My Reserves")
        print("7. Cancel Reservation")
        print("8. Logout")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            BookManager.show_all_books()
        elif choice == "2":
            search_books()
        elif choice == "3":
            reserve_book()
        elif choice == "4":
            renew_book()
        elif choice == "5":
            show_my_books()
        elif choice == "6":
            show_my_reserves()
        elif choice == "7":
            cancel_reservation()    
        elif choice == "8":
            current_user = None
            print("👋 Logged out successfully!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

def librarian_menu():
    global current_user
    while True:
        print(f"\n📚 Librarian Menu - {current_user.fullname}")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Show All Books")
        print("4. Show All Transactions")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Renew Membership")
        print("8. Show All Users")
        print("9. Logout")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_book()
        elif choice == "2":
            remove_book()
        elif choice == "3":
            BookManager.show_all_books()
        elif choice == "4":
            show_all_transactions()
        elif choice == "5":
            borrow_book()
        elif choice == "6":
            return_book()
        elif choice == "7":
            renew_membership()
        elif choice == "8":
            UserManager.show_all_users()
        elif choice == "9":
            current_user = None
            print("👋 Logged out successfully!")
            break
        else:
            print("❌ Invalid choice.")

def admin_menu():
    global current_user
    while True:
        print(f"\n👑 Admin Panel - {current_user.fullname}")
        print("=" * 40)
        print("📚 Book Management:")
        print("  1. Show All Books")
        print("  2. Add Book")
        print("  3. Remove Book")
        print("  4. Update Book Status")
        print("")
        print("👥 User Management:")
        print("  5. Show All Users")
        print("  6. Add Librarian")
        print("  7. Remove User")
        print("  8. Renew User Membership")
        print("")
        print("📋 Reports:")
        print("  9. Show All Transactions")
        print(" 10. Show All Reservations")
        print(" 11. Show Overdue Books")
        print("")
        print("⚙️ System:")
        print(" 12. Show Logs")
        print(" 13. Logout")
        print("=" * 40)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            BookManager.show_all_books()
        elif choice == "2":
            add_book()
        elif choice == "3":
            remove_book()
        elif choice == "4":
            update_book_status()
        elif choice == "5":
            UserManager.show_all_users()
        elif choice == "6":
            add_librarian()
        elif choice == "7":
            remove_user()
        elif choice == "8":
            renew_membership()
        elif choice == "9":
            show_all_transactions()
        elif choice == "10":
            show_all_reservations()
        elif choice == "11":
            BookManager.show_overdue_books()
        elif choice == "12":
            show_logs()
        elif choice == "13":
            current_user = None
            print("👋 Logged out!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

# ========== توابع عملیاتی ==========
def login():
    global current_user
    username = input("Please enter your Username: ")
    password = input("Please enter your Password: ")
    current_user = UserManager.login(username, password)
    if current_user:
        print(f"\n✅ Hi {current_user.fullname}, welcome to the Library!\n")
    
def register():
    fullname = input("Fullname: ")
    nationalID = input("National ID: ")
    phoneNumber = input("Phone Number: ")
    username = input("Username: ")
    password = input("Password: ")
    UserManager.add_member(fullname, nationalID, phoneNumber, username, password)

def add_librarian():
    fullname = input("Librarian's Fullname: ")
    nationalID = input("Librarian's National ID: ")
    phoneNumber = input("Librarian's Phone Number: ")
    username = input("Librarian's Username: ")
    password = input("Librarian's Password: ")
    UserManager.add_librarian(fullname, nationalID, phoneNumber, username, password)

def remove_user():
    nationalID = input("Enter Member's National ID to remove: ")
    UserManager.remove_user(nationalID)

def renew_membership():
    nationalID = input("Enter Member's National ID: ")
    UserManager.membershipـrenewal(nationalID)

def borrow_book():
    nationalID = input("Enter Member's National ID: ")
    book_id = input("Enter Book's ID: ")
    print("1. Borrow from reserve")
    print("2. Borrow normally")
    while True :
        choice = input("Enter your choice: ")
        if choice == "1":
            BookManager.borrow_from_reserve(book_id, nationalID)
            break
        elif choice == "2":
            BookManager.borrow_book(book_id, nationalID)
            break
        else :   
            print("Invalid Choice . Try again...")  

def return_book():
    nationalID = input("Enter Member's National ID: ")
    book_id = input("Enter Book's ID: ")
    BookManager.return_book(book_id, nationalID)

def reserve_book():
    global current_user
    book_id = input("Enter Book's ID: ")
    BookManager.reserve_book(book_id, current_user.nationalID)
    
def cancel_reservation():
    global current_user 
    book_id = input("Enter Book's ID: ")
    BookManager.cancel_reservation(book_id , current_user.nationalID)
    
        

def renew_book():
    global current_user
    book_id = input("Enter Book's ID: ")
    BookManager.continuation_book(book_id, current_user.nationalID)

def show_my_books():
    global current_user
    user = UserManager.findUserWithNationalID(current_user.nationalID)
    if not user:
        print("❌ User not found.")
        return

    if not user.borrowed_books:
        print("\n📭 You have no borrowed books.")
        return

    print("\n📋 Your Borrowed Books:")
    for book in user.borrowed_books:
        if book:
            print(f"{book.id} | {book.name} | {book.writer} | {book.status.value}")
        else:
            print("⚠️ A borrowed book is missing (None).")

def show_my_reserves():
    global current_user
    user = UserManager.findUserWithNationalID(current_user.nationalID)
    if not user:
        print("❌ User not found.")
        return

    if not user.reserved_books:
        print("\n📭 You have no reserved books.")
        return

    print("\n📋 Your Reserved Books:")
    for book in user.reserved_books:
        if book:
            print(f"{book.id} | {book.name} | {book.writer} | {book.status.value}")
        else:
            print("⚠️ A reserved book is missing (None).")

def show_all_transactions():
    if not BookManager.transactions:
        print("\n📭 No transactions found.")
        return

    print("\n📋 List of Transactions:")
    print("-" * 70)

    for trans in BookManager.transactions:
        book_name = trans.book.name if trans.book else "Unknown"
        member_name = trans.member.fullname if trans.member else "Unknown"

        status = "Borrowed"
        if trans.return_date:
            status = "Returned"

        print(f"Book: {book_name}")
        print(f"Member: {member_name}")
        print(f"Borrow Date: {trans.borrow_date.strftime('%Y-%m-%d')}")
        print(f"Due Date: {trans.due_date.strftime('%Y-%m-%d')}")
        print(f"Return Date: {trans.return_date.strftime('%Y-%m-%d') if trans.return_date else 'Not returned yet'}")
        print(f"Penalty: {trans.penalty:,} Toman")
        print(f"Status: {status}")
        print("-" * 70)
    

def show_all_reservations():
    has_reserve = False
    for book in BookManager.books:
        if book.reservations:
            has_reserve = True
            print(f"\n📌 Reservations for {book.id}:")
            for res in book.reservations:
                print(res)
    if not has_reserve :
        print("There is no reservation.")

def update_book_status():
    book_id = input("Enter Book's ID: ")
    book = BookManager.findBookWithID(book_id)
    if not book:
        print("❌ Book not found.")
        return

    print("Choose new status:")
    print("1. Available")
    print("2. Borrowed")
    print("3. Reserved")
    print("4. Lost")
    print("5. Damaged")

    choice = input("Enter choice: ")
    status_map = {
        "1": BookStatus.AVAILABLE,
        "2": BookStatus.BORROWED,
        "3": BookStatus.RESERVED,
        "4": BookStatus.LOST,
        "5": BookStatus.DAMAGED
    }

    if choice in status_map:
        BookManager.update_book_status(book_id, status_map[choice])
    else:
        print("❌ Invalid choice.")


def add_book():
    name = input("Book Name: ")
    writer = input("Writer: ")
    built_date = input("Built Date (YYYY-MM): ")
    genre = input("Genre: ")
    BookManager.add_book(name, writer, built_date, genre)

def remove_book():
    book_id = input("Enter Book's ID To Remove : ")
    BookManager.remove_book(book_id)

def search_books():
    while True:
        print("\n🔍 Search Books:")
        print("1. Search by Title")
        print("2. Search by Writer")
        print("3. Search by Title or Writer (All)")
        print("4. Cancel")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            search_type = "title"
            break
        elif choice == "2":
            search_type = "writer"
            break
        elif choice == "3":
            search_type = "all"
            break
        elif choice == "4":
            print("❌ Search cancelled.")
            return
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 4.")

    query = input("Enter search keyword: ").strip()

    if not query:
        print("❌ Please enter a search keyword.")
        return

    results = BookManager.search_books(query, search_type)

    if results:
        print(f"\n📚 Found {len(results)} book(s):")
        print("-" * 60)
        for book in results:
            print(f"{book.id} | {book.name} | {book.writer} | {book.status.value}")
    else:
        print("❌ No books found.")
        
        
def show_logs():
    print("📋 Logs feature not implemented yet.")

# ========== اجرای برنامه ==========
def showWelcomeScreen():
    while True:
        print("\n═══════════════════════════════════════════════════════════")
        print("         🌟 WELCOME TO LIBRARY Meta 🌟")
        print("═══════════════════════════════════════════════════════════")
        main_menu()
        if not running:
            break

# اجرا
showWelcomeScreen()