import tkinter as tk
from DB.persintence import Database
from controller.loan_service import LoanService
from controller.user_service import UserService
from controller.article_service import ArticleService
from views.login_view import LoginStandard


def main():
    
    db = Database()
    db.insert_tables()
    loan_controller = LoanService(db)
    user_controller = UserService(db)
    article_controller = ArticleService(db)
    root = tk.Tk()
    LoginStandard(root=root, user_service=user_controller, article_service=article_controller, loan_service=loan_controller)
    root.mainloop()

    #db.close_db() no olvidar

if __name__ == "__main__": 
    main()