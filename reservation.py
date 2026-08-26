from datetime import datetime, timedelta
from enums import BookStatus
import json

class Reservation:
    
    #class variable
    counter = 100
    
    def __init__(self, book, member , expiry_date , is_active):
        self.book = book
        self.member = member
        self.expiry_date = expiry_date 
        self.is_active = is_active 
        self.reservationID = f"R-{Reservation.counter}" 
        Reservation.counter += 1

    def is_expired(self):
        if self.expiry_date is None:
            return False  
        return datetime.now() > self.expiry_date

    def active(self):
        from bookManager import BookManager
        self.expiry_date = datetime.now() + timedelta(hours=24)
        self.book.status = BookStatus.RESERVED
        BookManager.update_book_status(self.book.id , BookStatus.RESERVED)
        
        
    def cancel(self): # وقتی یک شخصی  یک  رزرو یک کتاب را کنسل میکند دلیلی بر این نیست که ان کتاب available  باشد
        from bookManager import BookManager       
        self.is_active = False
        BookManager.update_reservation_status(self.book.id , self.member.nationalID)


    def borrow(self):
        from bookManager import BookManager
        if self.is_expired():
            print("Reservation expired!")
            self.cancel()
            return False
        self.is_active = False
        BookManager.update_reservation_status(self.book.id , self.member.nationalID)
        self.book.status = BookStatus.BORROWED
        BookManager.update_book_status(self.book.id , BookStatus.BORROWED)
        return True
         
    def __str__(self):
        status = "🟢 Active" if self.is_active else "🔴 Expired/Cancelled"
        expiry = self.expiry_date.strftime("%Y-%m-%d %H:%M") if self.expiry_date else "No expiry"
        return f"📌 {self.reservationID} | {self.book.name} | {self.member.fullname} | {status} | Expires: {expiry}"
    
    