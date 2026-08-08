from datetime import datetime, timedelta
from enums import UserRole , MembershipLevel

class Guesst(User) :
    
    def __init__(self , fullname , nationalID , phoneNumber , username , password , enterDate , expiredDate ):
        super().__init__(fullname , nationalID , phoneNumber , username , password , UserRole.MEMBER )
        self._borrowed_books = []  # لیست کتاب‌های امانت گرفته
        self._reserved_books = [] # لیست کتاب های رزور شده 
        self._enterDate = enterDate
        self._expiredDate = expiredDate 
        self.membership_level = MembershipLevel.BRONZE  # در ابتدای ساخت  کاربر  سطح عضویت کاربر برنز است .
        self.total_books_read = 0 
        
    def update_membership_level(self):
        
        old_level = self.membership_level
        
        if self.total_books_read >= 20:
            self.membership_level = MembershipLevel.PLATINUM
        elif self.total_books_read >= 10:
            self.membership_level = MembershipLevel.GOLD
        elif self.total_books_read >= 5:
            self.membership_level = MembershipLevel.SILVER
        else:
            self.membership_level = MembershipLevel.BRONZE 
            
        # بررسی اینکه ایا سطح عضویت تغییر کرده یا نه - برای نمایش پیغام مناسب    
        if old_level != self.membership_level:
        print(f"🎉 Congratulations! You've been upgraded to {self.membership_level.value.upper()}!")    
               
               
    def get_borrow_limit(self):
        if self.membership_level == MembershipLevel.PLATINUM:
            return 5
        elif self.membership_level == MembershipLevel.GOLD:
            return 4
        else:
            return 3
        
    def getExtendingDays(self):
        if self.membership_level == MembershipLevel.PLATINUM :
            return 7 
        elif self.membership_level == MembershipLevel.GOLD :
            return 5 
        elif self.membership_level == MembershipLevel.SILVER :
            return 3 
        else :
            return 0
            
        
       
        
    def borrow_book(self, book):
        self._borrowed_books.append(book)
        
        
    def reserve_book(self , book):
        self._reserved_books.append(book)
        
        
    def cancel_reserve_book(self , book):
        if book in self._reserved_books :
            self._reserved_books.remove(book)
            return True 
        return False
    
            
    def return_book(self, book):
        if book in self._borrowed_books:
            self._borrowed_books.remove(book)
            self.total_books_read += 1
            self.update_membership_level()
            return True
        return False 
        
    def getTotalBorrowedBooks(self):
        return len(self.borrowed_books)
    
    
    @property
    def borrowed_books(self):
        return self._borrowed_books
    
    @property
    def expiredDate(self) :
        return self._expiredDate 
    
    @expiredDate.setter 
    def expiredDate(self , date):
        self._expiredDate = date 
        
    
            
        