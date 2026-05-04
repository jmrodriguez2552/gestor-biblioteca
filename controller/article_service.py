from datetime import date,timedelta
from Models.article import Article

class ArticleService:

    def __init__(self, db):
        self.db = db
    
    
    def add_article(self, article:Article):
        
        found = self.db.get_article_by_title(article.title)
        if found is not None:
            raise Exception(f'Error el articulo {article.title} ya existe en la base de datos')
        
        article_id = self.db.insert_article(article.type.value, article.title, article.author, 
                               article.genre, article.location, article.loanable, article.days_loan)
        
        if article_id is None:
            raise Exception('Error al insertar el articulo en la base de datos')
        
        return True, 'Articulo añadido correctamente'
    

    def return_article(self, nif, title):
        
        user = self.db.get_user_by_nif(nif)
        article = self.db.get_article_by_title(title)

        if user is None or article is None:
            raise Exception('Usuario o artículo no encontrado')

        loan = self.db.get_loan_active(user.id, article.id)
        if loan is None:
            raise Exception('No existe un préstamo activo para ese usuario y artículo')

        today_date = date.today()
        today = today_date.strftime("%Y-%m-%d")
        limit = loan['limit_return']
        penalty = 0

        # Si la devolución es mayor que el límite de devolución se marca la fecha de multa al usuario y la penalización
        limit_date = date.fromisoformat(limit)
        if today_date > limit_date:
            user.date_penalty = today
            delay_days = (today_date - limit_date).days
            penalty = 1 * delay_days

        try:
            self.db.return_loan(loan['id'], today, penalty)
        
            return True, f'Articulo devuelto correctamente. Multa {penalty} €'
        
        except Exception as e:
            print(e)
    

    def get_articles_by_type(self, article_type):
        
        return self.db.articles_available_by_type(article_type.value)

