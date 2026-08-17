from enums import MembershipLevel
class Librarian(Staff):
    
    def __init__(self , fullname , nationalID , phoneNumber , username , password , hiredDate ):
        super().__init__( fullname , nationalID , phoneNumber , username , password  , MembershipLevel.LIBRARIAN )
        self._hiredDate = hiredDate
        
    @property
    def hiredDate():
        return self._hiredDate    