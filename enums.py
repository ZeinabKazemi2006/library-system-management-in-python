from enum import Enum

class BookStatus(Enum):
    AVAILABLE = "available"
    BORROWED = "borrowed"
    RESERVED = "reserved"
    LOST = "lost"
    DAMAGED = "damaged"
    
    

class UserRole(Enum):
    MEMBER = "member"           # عضو عادی
    LIBRARIAN = "librarian"     # کتابدار  
    MANAGER = "manager"         #  مدیر سیستم / ادمین 
    
    
class MembershipLevel(Enum):
    BRONZE = "bronze"
    SILVER = "silver"
    GOLD = "gold" 
    PLATINUM = "platinum"
       