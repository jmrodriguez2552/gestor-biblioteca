from Models.article import Article
from utils import ArticleType

class Investigation(Article):

    def __init__(self, title, author, genre, location, id = None):
        super().__init__(type=ArticleType.INVESTIGATION, 
                         title=title, 
                         author=author, 
                         genre=genre, 
                         location=location, 
                         days_loan=0, 
                         loanable=0, 
                         id=id
                         )
    

    def to_dict(self):
        return super().to_dict()