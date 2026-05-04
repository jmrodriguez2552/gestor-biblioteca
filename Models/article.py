from abc import ABC, abstractmethod
from utils import ArticleType
from typing import Optional


class Article(ABC):

    def __init__(self, type:ArticleType, title, author, genre, location, days_loan, loanable, id:Optional[int]=None):
        self.id = id
        self.type = type
        self.title = title
        self.author = author
        self.genre = genre
        self.location = location
        self.days_loan = days_loan
        self.loanable = loanable
        
    @abstractmethod
    def to_dict(self, include_id=True):

        data= {'Articulo': {self.__class__.__name__.lower()},
                'ID' : {self.id} , 
                'Tipo' : {self.type.value},
                'Título' : {self.title}, 
                'Autor' : {self.author}, 
                'Genero' : {self.genre}, 
                'Localización' : {self.location},
                'Días préstamo' : {self.days_loan},
                'Prestable' : {self.loanable}
        }

        if include_id:
            data['id'] = self.id
        
        return data
    

        