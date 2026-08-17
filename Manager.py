from enums import MembershipLevel
class Manager(Staff):
    
    def __init__(self , fullname , nationalID , phoneNumber , username , password   ):
        super.__init__(fullname , nationalID , phoneNumber , username , password , MembershipLevel.MANAGER)