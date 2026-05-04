import tkinter as tk
from tkinter import messagebox

class LoanFromUserView:

    def __init__(self, root, loan_service, article_id, on_success=None):

        self.loan_service = loan_service
        self.article_id = article_id
        self.on_success = on_success

        self.window = tk.Toplevel(root)
        self.window.title("Registrar préstamo")
        self.window.geometry("300x150")

        self.create_widgets()

    
    def create_widgets(self):

        tk.Label(
            self.window,
            text="NIF usuario"
        ).pack(pady=10)

        self.nif_entry = tk.Entry(self.window)
        self.nif_entry.pack()

        tk.Button(
            self.window,
            text="Confirmar préstamo",
            command=self.create_loan
        ).pack(pady=15)
    

    def create_loan(self):

        nif = self.nif_entry.get().strip()

        if not nif:
            messagebox.showwarning("Aviso", "Introduzca el NIF")
            return

        try:

            success, message = self.loan_service.create_loan_by_ids(
                nif,
                self.article_id
            )

            if success:

                messagebox.showinfo("Correcto", message)

                if self.on_success:
                    print("refrescando tabla")
                    self.on_success()

                self.window.destroy()

        except Exception as e:
            messagebox.showerror("Error", str(e))
    
