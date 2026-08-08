from datetime import datetime, timedelta

class UserManager :
    #static
    users = []
    
    
    @staticmethod
    def load_users_from_json():
        try :
            with open("users.json" , "r" , encoding = "utf-8") as f :
                data = json.load(f) #list of users
                
            for obj in data :
                if obj.get("role") == "member" :
                    user = Guesst(obj["fullname"] , obj["nationalID"] , obj["phoneNumber"] , obj["username"] , obj["password"] , obj["enterDate"] , obj["expiredDate"] )
                elif obj.get("role") == "librarian" :
                    user = Staff(obj["fullname"] , obj["nationalID"] , obj["phoneNumber"] , obj["username"] , obj["password"] , obj["enterDate"] )
                UserManager.users.append(user)  
                
            print(f"✅ {len(data)} users loaded from JSON.")  
            
        except FileNotFoundError:
            print("⚠️ users.json not found. Starting with empty list.")
        except Exception as e:
            print(f"❌ Error loading users: {e}")
            
                        
                    
        
        
    @staticmethod 
    def add_member( fullname , nationalID , phoneNumber , username , password , enterDate , expiredDate):
        if UserManager.findUserWithNationalID(nationalID) : #اگر ممبر  وجود داشت . دیکر  اضافه نکن 
            #  جلوگیری از تکراری شدن ممبر ها
            print(f"user with id {nationalID} already exist!")
            return
        
        member = Guesst( fullname , nationalID , phoneNumber , username , password , enterDate , expiredDate)
        UserManager.users.append(member)
        #  ساخت ابجکت برای اضافه کردن به فایل جی سان
        member_obj =   {
            "fullname" : fullname,
            "nationalID" : nationalID ,
            "phoneNumber" : phoneNumber ,
            "username" : username ,
            "password" : password ,
            "role" : "member",
            "enterDate" : enterDate ,
            "expiredDate" : expiredDate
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
    def add_sttaf(fullname , nationalID , phoneNumber , username , password , hiredDate ):
        if UserManager.findUserWithNationalID(nationalID) : #اگر ممبر  وجود داشت . دیکر  اضافه نکن 
            #  جلوگیری از تکراری شدن ممبر ها
            print(f"user with id {nationalID} already exist!")
            return
        
        sttaf = Staff(fullname , nationalID , phoneNumber , username , password , hiredDate)
        UserManager.users.append(sttaf)
        
        sttaf_obj =   {
            "fullname" : fullname,
            "nationalID" : nationalID ,
            "phoneNumber" : phoneNumber,
            "username" : username ,
            "password" : password ,
            "role" : "librarian",
            "hiredDate" : hiredDate 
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
    def removeUser(self , nationalID):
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
        print("user not found!")
        return False         
    
    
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
