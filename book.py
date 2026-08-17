from enums import BookStatus

class Book:
    
    # فیلد های مجاز کلاس  book 
    __slots__ = ["_name", "_writer", "_built_date", "_genre", "_status", "_id", "_reservations"]
    
    #Class Variable
    counter = 100

    def __init__(self, name, writer, built_date, genre , status, id = f"B-{Book.counter}" ):
        self._name = name
        self._writer = writer
        self._built_date = built_date
        self._genre = genre
        self._status = status
        self._id = id
        self.reservations =  []
        
    def is_borrowed(self): 
        # اگر کتابی تراکنش فعال داشته باشد در دست امانت است
        if BookManager.transactions : #  چک کردن اینکه تراکنش هایی موجود باشد 
            for transaction in BookManager.transactions :
                 if transaction.book.id == self.id and transaction.return_date == None : 
                     return True 
            return False   
        return False    
        

    @property
    def name(self):
        return self._name

    @property
    def id(self):
        return self._id

    @property
    def writer(self):
        return self._writer

    @property
    def built_date(self):
        return self._built_date

    @property
    def genre(self):
        return self._genre

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, status):
        self._status = status
    
    #magic methods
    def __str__(self):
        return f"{self.name} ({self.id}) - {self.status.value}"

    def __repr__(self):
        return f"Book('{self.name}', '{self.writer}')"