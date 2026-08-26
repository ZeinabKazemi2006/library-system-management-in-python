from datetime import datetime, timedelta 
from enums import UserRole , MembershipLevel
from Guesst import Guesst
from Manager import Manager
from Librarian import Librarian
import json

class UserManager :
    #class variable
    users = []
    
    @staticmethod
    def load_users_from_json():
        from  bookManager import BookManager 
        try :
            with open("users.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f) #list of users
            
        except FileNotFoundError:
            print("⚠️ users.json not found. Starting with empty list.")
            return
        except Exception as e:
            print(f"❌ Error loading users: {e}")
            
        else :
            user = None
            for obj in data :
                if obj["role"] == "manager" :
                    user = Manager(obj["fullname"] , obj["nationalID"] , obj["phoneNumber"] , obj["username"] , obj["password"] )
                    
                elif obj.get("role") == "member" :
                    membership_level = MembershipLevel(obj["membership_level"])
                    enterDate = datetime.fromisoformat(obj["enterDate"])
                    expiredDate = datetime.fromisoformat(obj["expiredDate"])
                    user = Guesst(obj["fullname"] , obj["nationalID"] , obj["phoneNumber"] , obj["username"] , obj["password"] , enterDate , expiredDate , membership_level , obj["total_books_read"] )
                    if obj["borrowd_books"] :
                        for bookID in obj["borrowd_books"] :
                            book =  BookManager.findBookWithID(bookID)
                            if book :
                                user.borrowed_books.append(book)
                            else :     
                                print(f"⚠️ Book with ID {bookID} not found. Skipping.")
                    if  obj["reserved_books"] :
                        for bookResId in obj["reserved_books"] :
                            bookRes = BookManager.findBookWithID(bookResId)
                            if bookRes :
                                user.reserved_books.append(bookRes)
                            else :
                                print(f"⚠️ Book with ID {bookID} not found. Skipping.")
   
                elif obj.get("role") == "librarian" :
                    hiredDate = datetime.fromisoformat(obj["hiredDate"])
                    user = Librarian(obj["fullname"] ,  obj["nationalID"] , obj["phoneNumber"] , obj["username"] , obj["password"] , hiredDate )
                
                if user :
                    UserManager.users.append(user)  
                
            print(f"✅ {len(data)} users loaded from JSON.")      
            
    @staticmethod
    def add_book_to_list_of_borrowedBook_user(bookID , memberNationalID):
        try :
            with open("users.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f)
        except FileNotFoundError :
            print("⚠️ users.json not found. Starting with empty list.")
            return
        except Exception as e :
            print(f"❌ Error loading users: {e}")
        else :
            for obj in data :
                if obj["nationalID"] == memberNationalID :
                    obj["borrowd_books"].append(bookID)
            with open("users.json" , "w" , encoding="utf-8") as f :
                json.dump( data , f , indent = 4)   
                
    @staticmethod
    def remove_book_from_list_of_borrowedBook_user(bookID , member):
        try :
            with open("users.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f)
        except FileNotFoundError :
            print("⚠️ users.json not found. Starting with empty list.")
            return
        except Exception as e :
            print(f"❌ Error loading users: {e}")
        else :
            for obj in data :
                if obj["nationalID"] == member.nationalID :
                    obj["borrowd_books"].remove(bookID)
                    obj["total_books_read"] += 1
                    obj["membership_level"] = member.membership_level.value
                    
            with open("users.json" , "w" , encoding="utf-8") as f :
                json.dump( data , f , indent = 4)   
     
    @staticmethod
    def add_book_to_list_of_reservedBook_user(bookID , memberNationalID) :
        try :
            with open("users.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f)
        except FileNotFoundError :
            print("⚠️ users.json not found. Starting with empty list.")
            return
        except Exception as e :
            print(f"❌ Error loading users: {e}")
        else :
            for obj in data :
                if obj["nationalID"] == memberNationalID :
                    obj["reserved_books"].append(bookID)
            with open("users.json" , "w" , encoding="utf-8") as f :
                json.dump( data , f , indent = 4)     
                
    @staticmethod
    def remove_book_from_list_of_reservedBook_user(bookID , nationalID):
        try :
            with open("users.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f)
        except FileNotFoundError :
            print("⚠️ users.json not found. Starting with empty list.")
            return
        except Exception as e :
            print(f"❌ Error loading users: {e}")
        else :
            for obj in data :
                if obj["nationalID"] == nationalID :
                    obj["reserved_books"].remove(bookID)
            with open("users.json" , "w" , encoding="utf-8") as f :
                json.dump( data , f , indent = 4)     

    @staticmethod 
    def add_member( fullname , nationalID , phoneNumber , username , password  ):
        
        if UserManager.findUserWithNationalID(nationalID) : #اگر ممبر  وجود داشت . دیکر  اضافه نکن 
            #  جلوگیری از تکراری شدن ممبر ها
            print(f"user with id {nationalID} already exist!")
            return
        
        enterDate = datetime.now()
        expiredDate = enterDate + timedelta(days=365)
        
        
        member = Guesst( fullname , nationalID , phoneNumber , username , password , enterDate , expiredDate , MembershipLevel.BRONZE , total_books_read = 0 )
        UserManager.users.append(member)
        #  ساخت ابجکت برای اضافه کردن به فایل جی سان
        member_obj =   {
            "fullname" : fullname,
            "nationalID" : nationalID ,
            "phoneNumber" : phoneNumber ,
            "username" : username ,
            "password" : password ,
            "role" : "member",
            "enterDate" : enterDate.isoformat() ,
            "expiredDate" : expiredDate.isoformat() ,
            "membership_level" : "bronze" ,
            "total_books_read" : 0 , 
             "borrowd_books" : [] ,
             "reserved_books" : []
             
        }
        
        try :
            with open("users.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f) #list of users
        except FileNotFoundError:
            data = []
            
        data.append(member_obj)
        with open("users.json" , "w" , encoding ="utf-8") as f : 
            json.dump( data , f)
            
        print(f"✅ Member '{fullname}' added successfully!")        
                
                   
  
    @staticmethod 
    def add_librarian(fullname , nationalID , phoneNumber , username , password  ):
        if UserManager.findUserWithNationalID(nationalID) : #اگر ممبر  وجود داشت . دیکر  اضافه نکن 
            #  جلوگیری از تکراری شدن ممبر ها
            print(f"user with id {nationalID} already exist!")
            return
        hiredDate = datetime.now()
        librarian = Librarian(fullname , nationalID , phoneNumber , username , password , hiredDate )
        UserManager.users.append(librarian)
        
        sttaf_obj =   {
            "fullname" : fullname,
            "nationalID" : nationalID ,
            "phoneNumber" : phoneNumber,
            "username" : username ,
            "password" : password ,
            "role" : "librarian",
            "hiredDate" : hiredDate.isoformat()
        }
        
        try :
            with open("users.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f) #list of users
        except FileNotFoundError:
            data = []
        
            
        data.append(sttaf_obj)
        with open("users.json" , "w" , encoding ="utf-8") as f : 
            json.dump( data , f)
            
        print(f"✅ Sttaf '{fullname}' added successfully!")      
        
    @staticmethod     
    def remove_user(nationalID):
        from  bookManager import BookManager 
        user = UserManager.findUserWithNationalID(nationalID)
        
        if not user :
            print(f"user with id {nationalID} not found!")
            return
        
        if user.role == UserRole.MEMBER and user.borrowed_books:
            borrowed_books_copy = user.borrowed_books.copy()
            for book in borrowed_books_copy:
                print(f"🔄 Returning borrowed book: {book.name}")
                BookManager.return_book(book.id, nationalID)
            
        #  کنسل کردن رزرو های کاربر که این رزرو ها در نهایت حذف میشوند هم از لیست رزرو های کتاب و هم از فایل جی سان و همچنین وضعیت کتاب بعد از  کنسل شدن رزرو بررسی و اپدیت میشود هم در لیست هم در فایل جی سان
        if user.role == UserRole.MEMBER and user.reserved_books :
            reserved_books_copy = user.reserved_books.copy() 
            for book_item in reserved_books_copy :
                BookManager.cancel_reservation(book_item.id , nationalID)
       
        # در صورتی که ممبر وجود داشت
        # حذف ممبر از لیست 
        UserManager.users.remove(user)
        
        # حذف ممبر از  فایل جی سان
        try :
            with open("users.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f) #list of users
        except FileNotFoundError:
           return       
            
        for obj in data : 
            if obj.get("nationalID") == nationalID :
                data.remove(obj)
        
        with open("users.json" , "w" , encoding = "utf-8") as f :
            json.dump( data , f )
        
        print(f"user with id {nationalID} removed!")    
      
    @staticmethod     
    def findUserWithNationalID( id ):
        for user in UserManager.users :
            if user.nationalID == id :
                return user 
        return None         
    
    
    @staticmethod 
    def findUserByUserName(self , username):
        for user in UserManager.users :
            if user.username == username :
                return user 
        print(f"user with username {username} not found!")    
        return None
    
    @staticmethod
    def login( username , password):
        for user in UserManager.users :
            if user.username == username and user.password == password :
                return user 
            
        print(f"user  with UserName {username} , Password {password} not found! ")  
        print(f"please register before login...")  
        return None
    
    # تمدید عضویت
    @staticmethod
    def membershipـrenewal( nationalID ):
        
        member = UserManager.findUserWithNationalID(nationalID)
        if not member :
            print(f"member with id {nationalID} not found!")
            return 
        
        if member.role != UserRole.MEMBER :
            print(f"user with id {nationalID} in not a member.")
            return
        
        if member.expiredDate > datetime.now() :
            print("Your membership has not yet expired.")
            return
        
        newDate = member.expiredDate + timedelta(days=365)
        member.expiredDate = newDate  #setter   اش اجرا میشود 
        
        try :
            with open("users.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f)
        except FileNotFoundError :
            return
        
        for obj in data :
            if obj.get("nationalID") == nationalID :
                obj["expiredDate"] = new_data 
        
        with open("users.json" , "w" , encoding = "utf-8") as f :
            json.dump( data , f)
            
        return True 
    
    @staticmethod
    def show_all_users():
        if not UserManager.users:
            print("\n📭 No users found.")
            return
    
        # تفکیک کاربران بر اساس نقش
        admins = []
        librarians = []
        members = []
    
        for user in UserManager.users:
            if user.role == UserRole.MANAGER:
                admins.append(user)
            elif user.role == UserRole.LIBRARIAN:
                librarians.append(user)
            elif user.role == UserRole.MEMBER:
                members.append(user)
    
        print("\n👥 All Users:")
        print("=" * 70)
    
        # ۱. نمایش ادمین‌ها
        if admins:
            print("\n🔹 Admins:")
            for admin in admins:
                print(f"  - {admin.fullname} | {admin.nationalID} | {admin.username}")
    
        # ۲. نمایش کتابدارها
        if librarians:
            print("\n🔸 Librarians:")
            for librarian in librarians:
                print(f"  - {librarian.fullname} | {librarian.nationalID} | {librarian.username}")
    
        # ۳. نمایش اعضا
        if members:
            print("\n🔹 Members:")
            for member in members:
                print(f"  - {member.fullname} | {member.nationalID} | {member.username} | Level: {member.membership_level.value}")
    
        print("\n" + "=" * 70)
        print(f"📊 Total Users: {len(UserManager.users)}")