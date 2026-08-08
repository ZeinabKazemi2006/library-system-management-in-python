class User(Person):
    
    def __init__(self , fullname , nationalID , phoneNumber , username , password , role):
        super().__init__(fullname , nationalID , phoneNumber)
        self._username = username 
        self._password = password 
        self._role = role
        
    
    @property
    def username(self):
        return self._username 
        
    @property 
    def password(self):
        return self._password
    @property
    def role(self):
        return self._role
        
        
        
       
        
         