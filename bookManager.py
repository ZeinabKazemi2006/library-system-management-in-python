from userManager import UserManager
from reservation import Reservation
from enums import BookStatus, UserRole, MembershipLevel
from Transaction import Transaction
from datetime import datetime, timedelta
import json
from book import Book

class BookManager():
    
    books = []  
    transactions = []
    
    
    @staticmethod           
    def findBookWithID(id):
        for book in BookManager.books :
            if book.id == id :
                return book 
         
        print(f" book with id {id} not found.")
        return None 
    
    @staticmethod              
    def getAvailableBooks():
        availableBooks = []
        for book in BookManager.books :
            if book.status == BookStatus.AVAILABLE :
                availableBooks.append(book)
   
    @staticmethod   
    def get_count_of_books():
        return len(BookManager.books)
    
    @staticmethod
    def checkCountOfborrowedBooksByMember( member):
        if member.getTotalBorrowedBooks() >=  member.get_borrow_limit() :
            print(f"you can borrows only { member.get_borrow_limit()} books  at the same time !")
            return None

    # توی این متد بیا چک کن که اگه لیست رزرو های یک کتاب تغییر کرد یعنی رزرو منقضی شده ای پاک شد .. ددلین رزرو بعدی رو فعال کن 
    @staticmethod
    def check_expired_reservations(book):
        """بررسی و حذف رزروهای منقضی شده"""
        if book.reservations :
            size_before = len(book.reservations)
            for res in book.reservations:
                if res.is_expired():
                    book.reservations.remove(res)
                    print(f"⏰ Reservation for '{res.book.name}' expired and removed.")
            size_after = len(book.reservations)    
            return (size_before , size_after)
               
        return (0,0)  
    
    @staticmethod
    def check_expired_reservations_inJson(bookId) :
        with open("books.json" , "r" , encoding = "utf-8") as f :
            data = json.load(f)
        for book_obj in data :
            if book_obj["id"] == bookId :
                if book_obj["reservations"]:
                    for res in book_obj["reservations"] :
                        if res["expiry_date"] :
                            if datetime.fromisoformat(res["expiry_date"]) < datetime.now() :
                                book_obj["reservations"].remove(res)
        
        with open("books.json" , "w" , encoding = "utf-8") as f:
            json.dump(data  , f , indent = 4)

    @staticmethod 
    def check_actived_reservations(book):
        if book.reservations :
            for res in book.reservations:
                if not res.is_active : 
                    book.reservations.remove(res)
                    print(f"⏰ Reservation for '{res.book.name}' removed.")
                        
    @staticmethod
    def check_actived_reservations_inJson(bookId) :
        
        with open("books.json" , "r" , encoding = "utf-8") as f :
            data = json.load(f)
        for book_obj in data :
            if book_obj["id"] == bookId :
                if book_obj["reservations"]:
                    for res in book_obj["reservations"] :
                        if not res["is_active"] :
                            book_obj["reservations"].remove(res)
                            
        with open("books.json" , "w" , encoding = "utf-8") as f:
            json.dump(data  , f , indent = 4)
                        
    
    # static methods
    @staticmethod
    def load_books_from_json():
        try:
            with open("books.json", "r", encoding="utf-8") as f:
                data = json.load(f)

            for obj in data:
                status_str = obj.get("status", "available")
                try:
                    status = BookStatus(status_str)
                except ValueError:
                    status = BookStatus.AVAILABLE  # پیش‌فرض
                
                book = Book(
                    name=obj["name"],
                    writer=obj["writer"],
                    built_date=obj["built_date"],
                    genre=obj["genre"],
                    status=status ,
                    id = obj["id"] 
                )
                
                    
                BookManager.books.append(book)


            print(f"✅ {len(data)} books loaded from JSON.")

        except FileNotFoundError:
            print("⚠️ books.json not found. Starting with empty list.")
        except Exception as e:
            print(f"❌ Error loading books: {e}")
            
    @staticmethod
    def load_list_reserve_of_book_from_json():
        try :
            with open("books.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f)
            for obj in data :
                book = BookManager.findBookWithID(obj["id"])
                if obj["reservations"] :
                    for res in obj["reservations"] :
                        member = UserManager.findUserWithNationalID(res["member_national_id"])
                        expiry_date = datetime.fromisoformat( res["expiry_date"]) if res["expiry_date"] else None
                        is_active = res["is_active"]
                        reservation = Reservation(book , member , expiry_date  , is_active )
                        book.reservations.append(reservation) 
                else :
                    book.reservations = []  
                      
            print("The reservation list for each book was successfully loaded and added.")    
                
        except FileNotFoundError:
            print("⚠️ books.json not found. Starting with empty list.")
        except Exception as e:
            print(f"❌ Error loading books: {e}")    
                    
            
    @staticmethod 
    def load_trans_from_json():
        try :
            with open("transactions.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f) #list if transactions
            for obj in data :
                book = BookManager.findBookWithID(obj["bookId"])
                member = UserManager.findUserWithNationalID(obj["memberID"])
                borrow_date = datetime.fromisoformat(obj["borrow_date"])
                due_date = datetime.fromisoformat(obj["due_date"])
                return_date = datetime.fromisoformat(obj["return_date"]) if obj["return_date"] else None                
                transaction = Transaction( book , member , borrow_date , due_date , return_date , obj["penalty"])   
                BookManager.transactions.append(transaction)
            
            print(f"✅ {len(data)} transactions loaded from JSON.")
    
        except FileNotFoundError :
            BookManager.transactions = []        
   
    @staticmethod
    def add_book(name, writer, built_date, genre):
        # ساختن کتاب جدید (با ID خودکار)
        size = len(BookManager.books)
        book_id = BookManager.books[size - 1].id
        num_id = int(book_id.split("-")[1])
        book = Book(name, writer, built_date, genre, status = BookStatus.AVAILABLE , id = f"B-{num_id + 1}") # با ایدی تولید شده 
        BookManager.books.append(book)
    
        # خواندن فایل موجود
        try:
            with open("books.json", "r", encoding="utf-8") as f:
                books_data = json.load(f)
        except FileNotFoundError:
            books_data = []

        # اضافه کردن کتاب جدید
        new_book_dict = {
            "name": name,
            "writer": writer,
            "built_date": built_date,
            "genre": genre,
            "id" : f"B-{num_id + 1}" , 
            "status": "available" , 
            "reservations" : []
        }
    
        books_data.append(new_book_dict)

        # ذخیره در فایل
        with open("books.json", "w", encoding="utf-8") as f:
            json.dump(books_data, f, indent=4, ensure_ascii=False)

        print(f"✅ Book '{name}' added successfully!")


    @staticmethod
    def remove_book(book_id):
        book_found = False

        # ۱. حذف از لیست کتاب‌ها
        for book in BookManager.books:
            if book.id == book_id:
                BookManager.books.remove(book)
                book_found = True
                break  # جلوگیری از ادامه پیمایش

        if not book_found:
            print(f"❌ Book with ID {book_id} not found in memory.")
            return

        # ۲. حذف از فایل JSON
        try:
            with open("books.json", "r", encoding="utf-8") as f:
                data = json.load(f)  # لیست دیکشنری‌ها

            # پیدا کردن و حذف
            obj_removed = False
            for obj in data:
                if obj.get("id") == book_id:
                    data.remove(obj)
                    obj_removed = True
                    break

            if not obj_removed:
                print(f"⚠️ Book with ID {book_id} found in memory but not in JSON file.")
                return

            # ۳. ذخیره مجدد فایل
            with open("books.json", "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)

            print(f"✅ Book with ID {book_id} removed successfully!")

        except FileNotFoundError:
            print("❌ books.json not found. Cannot remove from file.")
        except Exception as e:
            print(f"❌ Error updating books.json: {e}")
    
    
    @staticmethod
    def update_book_status(book_id, new_status):
        book = BookManager.findBookWithID(book_id) 
        book.status = new_status
        
        #  به‌روزرسانی در فایل JSON
        try:
            with open("books.json", "r", encoding="utf-8") as f:
                data = json.load(f)

            for obj in data:
                if obj.get("id") == book_id:
                    obj["status"] = new_status.value  # ذخیره به صورت رشته
                    break

            with open("books.json", "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)

            print(f"✅ Book {book_id} status updated to {new_status.value}.")

        except FileNotFoundError:
            print("❌ books.json not found. Status updated in memory only.")
        except Exception as e:
            print(f"❌ Error updating books.json: {e}")
            
     
    @staticmethod
    def show_all_books():
        if not BookManager.books:
            print("\n📭 No books available.")
            return

        print("\n📚 List of Books:")
        for book in BookManager.books:
            print(f"{book.id} | {book.name} | {book.writer} | {book.status.value}")   
             
    @staticmethod
    def show_overdue_books():
        overdue_books = []
        today = datetime.now()

        for trans in BookManager.transactions:
            if trans.return_date is None and trans.due_date < today:
                overdue_books.append(trans)

        if not overdue_books:
            print("\n✅ No overdue books.")
            return

        print("\n📕 Overdue Books:")
        print("-" * 60)
        for trans in overdue_books:
            days_late = (today - trans.due_date).days
            print(f"Book: {trans.book.name}")
            print(f"Member: {trans.member.fullname}")
            print(f"Due Date: {trans.due_date.strftime('%Y-%m-%d')}")
            print(f"Days Late: {days_late} days")
            print(f"Penalty: {days_late * 2000:,} Toman")
            print("-" * 60)      
            
    @staticmethod
    def search_books(query, search_type="all"):
        if not query or not query.strip():
            print("⚠️ Please enter a search term.")
            return []
    
        query = query.lower().strip()
        results = []
    
        for book in BookManager.books:
            match = False
    
            if search_type == "title":
                match = query in book.name.lower()
            elif search_type == "writer":
                match = query in book.writer.lower()
            else:  # all
                match = query in book.name.lower() or query in book.writer.lower()
    
            if match:
                results.append(book)
    
        return results        
        
    @staticmethod
    def add_trans_to_json(transaction):
        trans_obj = {
            "bookId" : transaction.book.id ,
            "memberID" : transaction.member.nationalID ,
            "penalty" : transaction.penalty ,
            "borrow_date" : transaction.borrow_date.isoformat() , 
            "due_date" : transaction.due_date.isoformat() ,
            "return_date" : transaction.return_date.isoformat()  if transaction.return_date else None
        }
        
        try :
            with open("transactions.json" , "r" , encoding = "utf-8") as f :
                 data = json.load(f)
                
        except FileNotFoundError :
            data = []
        
        
        data.append(trans_obj)
        with open("transactions.json" , "w" , encoding = "utf-8") as f :
            json.dump(data , f)
        print("✅ Transaction saved to JSON.")        

    @staticmethod          
    def borrow_book( bookID , memberNationalID):
        book = BookManager.findBookWithID(bookID)
        member = UserManager.findUserWithNationalID(memberNationalID)
         
        if not book :
            print(f"book with {bookID} not found!")
            return None 
        
        if not member :
            print(f"member with national id {memberNationalID} not found!")
            return None 
        
        if member.expiredDate < datetime.now() :
            print(f"Member {memberNationalID} Your membership has expired. Please renew it first.")
            return
        
        
        if book.status == BookStatus.AVAILABLE :
            BookManager.checkCountOfborrowedBooksByMember(member)
            BookManager.update_book_status( bookID , BookStatus.BORROWED )
            member.borrow_book(book)  # اضافه کردن کتاب به لیست کتاب های قرض گرفته شده کاربر
            UserManager.add_book_to_list_of_borrowedBook_user(bookID , memberNationalID)
        
            transaction = Transaction(book, member , borrow_date = datetime.now() , due_date = datetime.now() + timedelta(days=14) , return_date = None , penalty = 0 )
            BookManager.transactions.append(transaction) 
            BookManager.add_trans_to_json(transaction)  
            print(f"✅ Book '{book.name}' borrowed by {member.fullname}.")
            return transaction
        
        if book.status != BookStatus.AVAILABLE :
            print(f"this book with id {bookID} is not avaolable at the moment!")
            
 
    @staticmethod  #بازگشت کتاب 
    def return_book(bookID, memberNationalID):
        book = BookManager.findBookWithID(bookID) 
        member = UserManager.findUserWithNationalID(memberNationalID)
        
        if not book:
            print(f"❌ Book with ID {bookID} not found.")
            return
        
        if not member :
            print(f"member with national id {memberNationalID} not found!")
            return None 

        if not book.is_borrowed() :
            print(f"❌ Book '{book.name}' is not borrowed.")
            return
        
        # پیدا کردن تراکنش فعال برای این کتاب و عضو
        for transaction in BookManager.transactions:
            if transaction.book == book and transaction.member == member and transaction.return_date is None:
                #transaction.return_date is None  یعنی اگر کتاب هنوز برگردانده نشده 
                penalty = transaction.return_book() # book available
                # اپدیت کردن پنالتی و تاریخ بازگشت  تراکنش مد نظر در فایل جی سان 
                with open("transactions.json" , "r" , encoding = "utf-8") as f :
                    data = json.load(f)
                for trans in data : 
                    if trans["bookId"] == book.id and trans["memberID"]  == member.nationalID and  trans["return_date"] == None :
                        trans["return_date"] = datetime.now().isoformat()
                        trans["penalty"] = penalty 
                             
                    
                with open("transactions.json" , "w" , encoding = "utf-8") as f :
                    json.dump(data , f) 
                
                member.return_book(book) # پاک کردن کتاب برگردانده شده از لیست کتاب های قرض گرفته شده کاربر
                UserManager.remove_book_from_list_of_borrowedBook_user(bookID , member)
                BookManager.check_expired_reservations(book)
                BookManager.check_expired_reservations_inJson(book.id)
                # حال کتاب بعد برگردانده شدن در دسترس است باید چک کنیم ایا رزروی برای این کتاب وجود دارد که ددلاین اش را مشخص کنیم.                                           
                if book.reservations :
                    book.reservations[0].active() # رزرو اول  لیست فعال میشه 
                    BookManager.active_first_reservation_in_json(book.id)
                        
                    
                print(f"✅ Book '{book.name}' returned by {member.fullname}.")
                if penalty > 0:
                    print(f"⚠️ Penalty: {penalty} Toman for {transaction.days_late()} days late.")
                return

        print(f"❌ No active transaction found for this book and member.")
        
        
    @staticmethod 
    def active_first_reservation_in_json(bookId) :
        with open("books.json" , "r" , encoding = "utf-8") as f :
            data = json.load(f)
            
        for book_obj in data :
            if book_obj["id"] == bookId :
                if book_obj["reservations"] :
                    expiry_date = datetime.now() + timedelta(hours = 24)
                    book_obj["reservations"][0]["expiry_date"] = expiry_date.isoformat()
                    break
                
        with open("books.json" , "w" , encoding = "utf-8") as f :
            json.dump( data , f , indent = 4 )  
            
            
    @staticmethod
    def update_reservation_status(bookId , nationalID) :
        with open("books.json" , "r" , encoding = "utf-8") as f :
            data = json.load(f)
        for book_obj in data :
            if book_obj["id"] == bookId :
                for res in book_obj["reservations"] :
                    if res["member_national_id"] == nationalID :
                        res["is_active"] = False 
                        break
                        
        with open("books.json" , "w" , encoding = "utf-8") as f :
            json.dump(data , f , indent = 4)    
        

    @staticmethod        
    def reserve_book( bookID , nationalID):
        book = BookManager.findBookWithID(bookID)
        member = UserManager.findUserWithNationalID(nationalID)
        
        if  not book :
            print(f"book with id {bookID} not found!")
            return 
        if not member :
            print(f"member with id {memberNationalID} not found!")
            return

        # چک کردن اینکه عضویت کاربر تمام نشده باشد 
        if member.expiredDate < datetime.now() :
            print(f"Member {memberNationalID} Your membership has expired. Please renew it first.")
            return
        
        if book.status  == BookStatus.LOST or book.status == BookStatus.DAMAGED :
            print(f"this book not available at the momemt!")
            return
        
        if member.reserved_books :
            for book_item in member.reserved_books :
                if book_item.id == bookID :
                    print(f"You currently have a reservation for this book.")
                    return
                
        if member.borrowed_books :
            for book_borrowed in member.borrowed_books :
                if book_borrowed.id == bookID :
                    print("You currently have this book on loan.")
                    return 
                    
            
        before , after = BookManager.check_expired_reservations(book)
        BookManager.check_expired_reservations_inJson(book.id)
        
        member.reserve_book(book) #اضافه کردن به لیست رزرو های کاربر 
        UserManager.add_book_to_list_of_reservedBook_user(bookID , nationalID)
        reservation =  Reservation(book , member , expiry_date = None , is_active = True) 
        
        # if book.reservations :
        #     if book.is_borrowed() :
        #         BookManager.update_book_status(book.id , BookStatus.BORROWED  )
        #     else :
        #         BookManager.update_book_status(book.id , BookStatus.RESERVED  )
                
        if  (not book.reservations)  and (not  book.is_borrowed() ):
            print("book reserved")
            BookManager.update_book_status(bookID , BookStatus.RESERVED  )                    
                    
         
        book.reservations.append(reservation)
        
        res_obj = {
            "member_national_id" : nationalID ,
            "expiry_date" : None  ,
            "is_active" : True
        }
        
        with open("books.json" , "r" , encoding = "utf-8" ) as f :
            data = json.load(f)
            
        for obj in data :
            if obj["id"] == book.id :
                obj["reservations"].append(res_obj)
                break
        
        with open("books.json" , "w" , encoding = "utf-8") as f :
            json.dump( data , f , indent = 4 )
            
            
        if before > after :
            book.reservations[0].active()
            BookManager.active_first_reservation_in_json(book.id)
            
        print(f"✅ Book '{book.name}' reserved by {member.fullname} ")
        
        
    @staticmethod
    def find_reservation_with_ID(id , bookID):
        book = BookManager.findBookWithID(bookID)
        if not book :
            print(f"book with id {bookID} not found!")
            return
        
        for res in book.reservations:
            if res.reservationID == id :
                return res 
        return None   
         
    @staticmethod 
    def borrow_from_reserve(bookID , nationalID):
        book = BookManager.findBookWithID(bookID)
            
        if not book :
            print(f" book with id {bookID} not found!")
            return
        
        if book.is_borrowed() :
            print(f"book with id {bookID} already borrowed")
            return
            
        member = UserManager.findUserWithNationalID(nationalID)
        
        if not member :
            print(f"member with id {nationalID} not found!")
            return
        
        BookManager.check_expired_reservations(book) # حذف رزرو های منقضی شده 
        BookManager.check_expired_reservations_inJson(book.id)
        
        if book.reservations :
            res = book.reservations[0]
            if res.is_expired == None :
                res.active()
                BookManager.active_first_reservation_in_json(book.id)
        else :
            print("any reservations not found for this book") 
            BookManager.update_book_status( book.id , BookStatus.AVAILABLE)
            BookManager.borrow_book(bookID , nationalID)
            return   
        
        if  res.member.nationalID != nationalID  :
            print(f"the first reservation for this book not bellong to member {nationalID}") 
            return
             
        # اگر به اینجا رسیدیم یعنی همچی  اوکیه 
        # تبدیل رزرو به امانت
        BookManager.checkCountOfborrowedBooksByMember(member) # اگه اوکی بود برنامه ادامه میدهد  
        res.borrow()
        member.borrow_book(book)  # اضافه کردن کتاب به لیست کتاب های قرض گرفته شده کاربر
        UserManager.add_book_to_list_of_borrowedBook_user(bookID , nationalID) 
        member.cancel_reserve_book(book) # حذف کتاب از لیست رزرو های کاربر
        UserManager.remove_book_from_list_of_reservedBook_user(bookID , nationalID)
        BookManager.check_actived_reservations(book) # حذف رزرو های غیر فعال
        BookManager.check_actived_reservations_inJson(book.id)
        
         
        transaction = Transaction(book, member , borrow_date = datetime.now() , due_date = datetime.now() + timedelta(days=14) , return_date = None , penalty = 0 )
        BookManager.transactions.append(transaction) 
        BookManager.add_trans_to_json(transaction) 
        print(f"✅ Book '{res.book.name}' borrowed by {member.fullname}.")
        return transaction  
        
    @staticmethod
    def cancel_reservation(bookID , nationalID):
        book = BookManager.findBookWithID(bookID)
            
        if not book :
            print(f" book with id {bookID} not found!")
            return    
        
        #  حذف رزرو های منقضی شده از لیست رزرو های یک کتاب و همچنین در فایل جی سان
        before , after = BookManager.check_expired_reservations(book) 
        BookManager.check_expired_reservations_inJson(book.id) 
        
        if book.reservations :
            if before > after :
                book.reservations[0].active()
                BookManager.active_first_reservation(book.id)

        member = UserManager.findUserWithNationalID(nationalID)
            
        if not member :
            print(f"member with id {nationalID} not found!")
            return
        
        reservation = None 
        is_reservation_exist = False    
        if book.reservations :
            for res in book.reservations :
                if  res.is_active and res.member.nationalID == nationalID :
                    is_reservation_exist = True
                    reservation = res
                    break
                    
        if not is_reservation_exist :  # چک کردن اینکه ایا رزروی با این ایدی کتاب و متعلق به این ممبر وجود دارد یا خیر 
            print(f"reservation (active) not found!")
            return
        
        # اگر به اینجا رسیدیم یعنی همچی  اوکیه 
        # میتونیم حالا این رزرو  را کنسل کنیم
        reservation.cancel()
        BookManager.check_actived_reservations(book) # حذف رزرو های غیر فعال 
        BookManager.check_actived_reservations_inJson(book.id)
        member.cancel_reserve_book(book) # حذف کتاب از لیست رزرو های کاربر
        UserManager.remove_book_from_list_of_reservedBook_user(bookID , nationalID) # حذف کتاب از لیست رزرو های کاربر در لیست جی سان
        
        # تعیین وضعیت کتاب پس از کنسل کردن رزرو 
        if  (not book.is_borrowed() ) and (not book.reservations) and (book.status != BookStatus.LOST) and (book.status != BookStatus.DAMAGED) :
            BookManager.update_book_status(book.id ,  BookStatus.AVAILABLE )
        if book.reservations :
            if book.is_borrowed() :
                BookManager.update_book_status(book.id , BookStatus.BORROWED )
            else :                                                                 
                BookManager.update_book_status(book.id , BookStatus.RESERVED )
                    
        print(f"✅ Reservation for '{book.name}' cancelled.")
        return True
    
    # تمدید کتاب 
    @staticmethod
    def continuation_book(bookID , nationalID):
        book = BookManager.findBookWithID(bookID) 
        if not book :
            print(f"book with id {bookID} not found!")
            return
        #چک کردن اینکه کتاب مد نظر در دست امانت باشد 
        if not book.is_borrowed() :
            print(f"book with id {bookID} did not borrow!")
            return  
            
        member = UserManager.findUserWithNationalID(nationalID)
        if not member:
            print(f"member with id {nationalID} not found!")
            return
        # چک کردن  انقضای عضویت کاربر
        if member.expiredDate < datetime.now() :
            print(f"Member {nationalID} Your membership has expired. Please renew it first.")
            return
        
        #  اگه رزرو فعالی وجود داشته باشد  نمیتوان کتاب را تمدید کرد 
        BookManager.check_expired_reservations(book)
        BookManager.check_expired_reservations_inJson(book.id)
        
        if book.reservations :
            print(f"you can not continue reaging this book. because book with id {book.id} is in Waiting list")
            return
                
        
        for transaction in BookManager.transactions :
            if transaction.book == book and transaction.member == member and transaction.return_date == None :
                transaction.due_date = transaction.due_date + timedelta(days=7) #  اپدیت کردن لیست transactions
                # اپدیت کردن تراکنش در غایل جی سان
                with open("transactions.json" , "r" , encoding = "utf-8") as f :
                    data = json.load(f)
                for trans in data : 
                    if trans["bookId"] == book.id and trans["memberId"]  == member.nationalID and  trans["return_date"] == None :
                        due_date = datetime.fromisoformat(trans["due_date"])
                        new_date = due_date + timedelta(days = 7)
                        trans["due_date"] = new_date.isoformat()
                        break
                            
                    
                with open("transactions.json" , "w" , encoding = "utf-8") as f :
                    json.dump(data, f, indent=4, ensure_ascii=False)                                     
                print(f"The book with id {bookID} has been renewed.")
                return True 
            
        print(f"Transaction not found")  
        return False    
         