from Models.article import Article
from utils import ArticleType

class Book(Article):
    
    def __init__(self, title, author, genre, location, id = None):
        super().__init__(type=ArticleType.BOOK,
                        title=title, 
                        author=author, 
                        genre=genre, 
                        location=location, 
                        days_loan=14, 
                        loanable=1, 
                        id=id
                        )
    
    def to_dict(self):
        return super().to_dict()
