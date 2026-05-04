from datetime import date, datetime, timedelta
from Models.users import User
from Models.article import Article


class LoanService:
    def __init__(self, db):
        self.db = db
    

    def create_loan(self, nif, title):

        user = self.db.get_user_by_nif(nif)

        if user is None:
            raise Exception('Usuario no encontrado, procede a dar de alta')
        
        article = self.db.get_article_by_title(title)

        if article is None:
            raise Exception('Artículo no encontrado, proceda a dar de alta antes de prestarlo')

        # Comprobamos límite de préstamos activos
        number_loans = self.db.get_count_active_loans(user.id)
        if number_loans >= 3:
            return False, f"El usuario {user['name']} ya tiene el máximo de préstamos activos"
        
        # Comprobamos que el articulo sea prestable
        if article.loanable == 0:
            return False, 'Este material no es prestable'
        
        # Calculamos la fecha de préstamo y devolución
        loan_date_obj = date.today()
        limit_return_obj = loan_date_obj + timedelta(days=article.days_loan)
        loan_date = loan_date_obj.strftime("%Y-%m-%d")
        limit_return = limit_return_obj.strftime("%Y-%m-%d")

        # Registramos el préstamo
        try:
            self.db.insert_loan(user.id, article.id, loan_date, limit_return)

            return True, 'Préstamo registrado correctamente'
        except Exception as e:
            print(f"Error al intentar registrar préstamo: {e}")
    

    def create_loan_by_ids(self, nif, article_id):

        user = self.db.get_user_by_nif(nif)

        if user is None:
            raise Exception("Usuario no encontrado")

        article = self.db.get_article_by_id(article_id)

        if article is None:
            raise Exception("Artículo no encontrado")

        if self.db.get_count_active_loans(user.id) >= 3:
            return False, "El usuario ha alcanzado el límite de préstamos"

        if not article.loanable:
            return False, "El artículo no es prestable"

        loan_date = date.today()
        limit_return = loan_date + timedelta(days=article.days_loan)

        self.db.insert_loan(
            user.id,
            article.id,
            loan_date,
            limit_return
        )

        return True, "Préstamo registrado correctamente" 
    



