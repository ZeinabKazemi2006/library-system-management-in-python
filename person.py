class Person():
    def __init__(self , fullname , nationalID , phoneNumber):
        self._fullname = fullname 
        self._nationalID = nationalID 
        self._phoneNumber = phoneNumber 
    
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
    
    
    