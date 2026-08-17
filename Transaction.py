from datetime import datetime, timedelta
from enums import BookStatus

class Transaction:
    def __init__(self, book, member , borrow_date  , due_date , return_date , penalty ):
        self.book = book
        self.member = member
        self.borrow_date = borrow_date
        self.due_date = due_date # ۱۴ روز مهلت
        self.return_date = return_date  #  کتاب هنوز تحویل داده نشده 
        self.penalty = penalty


    def days_late(self):
        if self.return_date: #  no None
            return (self.return_date - self.due_date).days  #محاسبه روز های دیرکرد  
        return (datetime.now() - self.due_date).days

    def calculate_penalty(self):
        days = self.days_late()
        if days <= 0:
            return 0
        return days * 2000  # ۲۰۰۰ تومان برای هر روز دیرکرد

    def return_book(self): # بازگشت کتاب 
        self.return_date = datetime.now() # تاریخ بازگشت 
        self.penalty = self.calculate_penalty()
        self.book.status = BookStatus.AVAILABLE  # کتاب در دسترس میشود 
        BookManager.update_book_status( self.book.id , BookStatus.AVAILABLE )
        return self.penalty