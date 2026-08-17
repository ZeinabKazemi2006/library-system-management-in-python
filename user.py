class User:
    
    def __init__(self , fullname , nationalID , phoneNumber , username , password , role):
        
        self._fullname = fullname 
        self._nationalID = nationalID 
        self._phoneNumber = phoneNumber 
        self._username = username 
        self._password = password 
        self._role = role
    
    #read-only    
    @property 
    def nationalID(self):
        return self._nationalID 
    
    @property
    def fullname(self):
        return self._fullname 
    
    @property 
    def phoneNumber(self):
        return self._phoneNumber 
    
    @property
    def username(self):
        return self._username 
        
    @property 
    def password(self):
        return self._password
    @property
    def role(self):
        return self._role
        
        
        
       
        
         