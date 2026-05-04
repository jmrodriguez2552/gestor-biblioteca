from Models.books import Book
from Models.article import Article
from Models.cds import Cd
from Models.dvds import Dvd
from Models.magazines import Magazines
from Models.investigation import Investigation
from utils import ArticleType


class ArticleFactory:
    
    @staticmethod
    def create_from_row(row):

        article_type = ArticleType(row['type'])

        if article_type == ArticleType.BOOK:
            return Book(
                row['title'],
                row['author'],
                row['genre'],
                row['location'],
                row['id']
            )
        elif article_type == ArticleType.CD:
            return Cd(
                row['title'],
                row['author'],
                row['genre'],
                row['location'],
                row['id']
            )
        elif article_type == ArticleType.DVD:
            return Dvd(
                row['title'],
                row['author'],
                row['genre'],
                row['location'],
                row['id']
            )
        elif article_type == ArticleType.MAGAZINE:
            return Magazines(
                row['title'],
                row['author'],
                row['genre'],
                row['location'],
                row['id']
            )
        elif article_type == ArticleType.INVESTIGATION:
            return Investigation(
                row['title'],
                row['author'],
                row['genre'],
                row['location'],
                row['id']
            )
        else:
            raise Exception("Tipo de artículo desconocido")