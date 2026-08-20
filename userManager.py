from datetime import datetime, timedelta , isoformat
from enums import MembershipLevel
import BookManager
class UserManager :
    
    #class variable
    users = []
    
    @staticmethod
    def initializing_manager():
        try :
            with open("users.json" , "r" , encoding ="utf-8") as f :
                data = json.load(f)
            for obj in data :
                if obj.get["role"] == "manager" :
                    manamer = Manager(obj["fullname"] , obj["nationalID"] , obj["phoneNumber"] , obj["username"] , obj["password"] )
                    UserManager.users.append(manager) 
                    break 
            
        except FileNotFoundError :
            print("⚠️ users.json not found. Starting with empty list.")
        except Exception as e:
            print(f"❌ Error loading users: {e}")
               
    
    @staticmethod
    def load_users_from_json():
        try :
            with open("users.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f) #list of users
            
        except FileNotFoundError:
            print("⚠️ users.json not found. Starting with empty list.")
            return
        except Exception as e:
            print(f"❌ Error loading users: {e}")
        else :
            for obj in data :
                if obj.get("role") == "member" :
                    membership_level = MembershipLevel(obj["membership_level"])
                    user = Guesst(obj["fullname"] , obj["nationalID"] , obj["phoneNumber"] , obj["username"] , obj["password"] , obj["enterDate"] , obj["expiredDate"] , membership_level , obj["total_books_read"] )
                    for bookID in obj["borrowd_books"] :
                       book =  BookManager.findBookWithID(bookID)
                       user.borrowed_books.append(book)
                    for bookResId in obj["reserved_books"] :
                        bookRes = BookManager.findBookWithID(bookResId)
                        user.reserved_books.append(bookRes)
                 
                elif obj.get("role") == "librarian" :
                    user = Librarian(obj["fullname"] , obj["nationalID"] , obj["phoneNumber"] , obj["username"] , obj["password"] , obj["enterDate"] )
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
    def remove_book_from_list_of_borrowedBook_user(bookID , memberNationalID):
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
                    obj["borrowd_books"].remove(bookID)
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
                if obj["nationalID"] == memberNationalID :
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
        expiredDate = enterDate + timedelta(dayes=365)
        
        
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
            "total_books_read" : 0
             "borrowd_books" : [] ,
             "reserved_books" : []
             
        }
        
        try :
            with open("users.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f) #list of users
        except FileNotFoundError:
            data = []
        
            
        new_data = data.append(member_obj)
        with open("users.json" , "w" , encoding ="utf-8") as f : 
            json.dump( new_data , f)
            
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
        
            
        new_data = data.append(sttaf_obj)
        with open("users.json" , "w" , encoding ="utf-8") as f : 
            json.dump( new_data , f)
            
        print(f"✅ Sttaf '{fullname}' added successfully!")      
        
    @staticmethod     
    def remove_user(self , nationalID):
        user = findUserWithNationalID(nationalID)
        if not user :
            print(f"user with id {nationalID} not found!")
            return
        
        # در صورتی که ممبر وجود داشت
        # حذف ممبر از لیست 
        UserManager.users.remove(user)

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
        print(f"user with national id {id} not found!")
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