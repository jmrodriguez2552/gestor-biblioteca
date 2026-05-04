from typing import Optional
from Models.users import User
from Models.article import Article




class Loan:
    def __init__(self, user:User, article:Article, loan_date, date_return):
        self.user = user
        self.article = article
        self.loan_date = loan_date
        self.date_return = date_return
        
    
    def to_dict(self):
        return {
            'Préstamo': {self.id},
            'Id Usuario' : {self.user.id},
            'Material': {self.article.type.value},
            'Fecha Prestamo' : {self.loan_date},
            'Fecha devolución': {self.date_return},
            
        }