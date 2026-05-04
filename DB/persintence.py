import sqlite3 as sq
import os
from Models.article import Article
from Models.users import User
from controller.factory.article_factory import ArticleFactory
from controller.factory.user_factory import UserFactory
from utils import ArticleType


class Database:
    def __init__(self, db='library.db'):
        self.con = sq.connect(db) #Crear DB sino existe y conectar
        self.con.row_factory = sq.Row  # Con esto se accede a los resultados en forma diccionario en vez de tuplas (por defecto) user['nif] en vez de user[1]
        
    # Función para crear las tablas pasando el script_sqlite.txt creado
    # Las fechas para que funcionen bien se recomienda insertar en python en formato 'YYYY-MM-DD' ya que sqlite las procesa en la DB como TEXT
    def insert_tables(self):

        script_path = os.path.join(os.path.dirname(__file__),"script_sqlite.txt")
        
        try:
            # 1- Leemos el archivo
            with open(script_path, 'r', encoding='utf-8') as file_sql:
                script_sql = file_sql.read()

            # 2- Ejecutamos el script
            cur = self.con.cursor()
            cur.executescript(script_sql)
            
            # 3- Ejecutar
            self.con.commit()
            print('Tablas creadas correctamente')

        except sq.Error as e:
            print(f'Error al ejecutar el script: {e}')    
    

    def close_db(self):
        self.con.close()


    def insert_user(self, nif, name, date_birth, address, email, phone, rol):
        
        try:
            cur = self.con.cursor()
            cur.execute("""
                        INSERT INTO user (nif, name, date_birth, address, email, phone, rol)
                        VALUES (?, ?, ?, ?, ?, ?, ?)""", (nif, name, date_birth, address, email, phone, rol))
            
            self.con.commit()
            print(f'Usuario: {name} insertado correctamente')
            return cur.lastrowid # Devuelve el id del registro del user
            
        except sq.Error as e:
            print(f'Error al realizar insert: {e}')
            return None


    def get_user_by_nif(self, nif):

        cur = self.con.cursor()
        cur.execute("""
            SELECT *
            FROM user
            WHERE nif = ?
        """, (nif,))

        row = cur.fetchone()

        if row:
            return UserFactory.create_from_row(row)
        
        return None
    


    def insert_article(self, type_article, title, author, genre, location, loanable, days_loan):

        try:
            cur = self.con.cursor()
            cur.execute("""
                        INSERT INTO article (type, title, author, genre, location, loanable, days_loan)
                        VALUES (?, ?, ?, ?, ?, ?, ?)""", (type_article, title, author, genre, location, loanable, days_loan))
            
            self.con.commit()
            print(f'Articulo: {type_article} y titulo: {title} insertado correctamente')

            return cur.lastrowid
        
        except sq.Error as e:
            print(f'Error al realizar insert: {e}')
            return None


    def get_article_by_title(self, title):

        cur = self.con.cursor()
        cur.execute("""
            SELECT *
            FROM article
            WHERE title = ?
        """, (title,))

        row = cur.fetchone()
        if row:
            return ArticleFactory.create_from_row(row=row)
        
        return None
    

    def get_article_by_id(self, article_id) -> Article | None: 
        cur = self.con.cursor() 
        cur.execute("""SELECT * FROM article WHERE id = ?""", (article_id,))
        row = cur.fetchone()
        if row is None:
            return None
        
        return Article(
            id=row["id"],
            title=row["title"],
            author=row["author"],
            genre=row["genre"],
            location=row["location"],
            days_loan=row["days_loan"],
            loanable=row["loanable"],
            type=ArticleType(row["type"])
        )


    def articles_available_by_type(self,article_type):

        try:

            cur = self.con.cursor()
            cur.execute("""SELECT *
                FROM article
                WHERE type = ?
                AND loanable = 1
                AND id NOT IN (
                    SELECT article_id
                    FROM loan
                    WHERE date_return IS NULL)""",
                    (article_type,))
            
            rows = cur.fetchall()
            
            return [ArticleFactory.create_from_row(row=row) for row in rows]
        
        except sq.Error  as e:
            print("Error:", e)
            return []

    def insert_loan(self, user_id, article_id, loan_date, limit_return): 
        try:
            cur = self.con.cursor() 
            cur.execute("""INSERT INTO loan (user_id, article_id, loan_date, limit_return) 
                        VALUES (?, ?, ?, ?) """, (user_id, article_id, loan_date, limit_return))
             
            self.con.commit()
            print(f'Articulo: {article_id} prestado correctamente al usuario: {user_id}')
            return cur.lastrowid

        except sq.Error as e:
            print(f'Error al realizar insert: {e}')
            return None 

    
    
    def get_count_active_loans(self, user_id): 
        cur = self.con.cursor() 
        cur.execute("""SELECT COUNT(*) AS total FROM loan 
                       WHERE user_id = ? AND date_return IS NULL""", (user_id,))
        
        row = cur.fetchone()
        
        return row["total"] if row else 0 # Devuelve los prestamos activos sino tiene devuelve cero. 
    


    def get_loan_active(self, user_id, article_id):
        cur = self.con.cursor() 
        cur.execute("""SELECT * FROM loan WHERE user_id = ? AND article_id = ? AND date_return IS NULL""", (user_id, article_id))
        row =cur.fetchone()
        return row
    

    def return_loan(self, loan_id, date_return, penalty):
        cur = self.con.cursor()
        cur.execute("""UPDATE loan SET date_return = ?, penalty = ? WHERE id = ?""", (date_return, penalty, loan_id))

        self.con.commit()
        return loan_id
    

    def get_article_by_id(self, article_id):

        cur = self.con.cursor()

        cur.execute("""
            SELECT * FROM article
            WHERE id = ?
        """, (article_id,))

        row = cur.fetchone()

        if row:
            from controller.factory.article_factory import ArticleFactory
            return ArticleFactory.create_from_row(row)

        return None
