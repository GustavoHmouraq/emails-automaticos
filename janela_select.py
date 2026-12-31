import customtkinter as ctk
 


import customtkinter as ctk

def abrir_janela(app, email, senhaa):
    janela = ctk.CTkToplevel(app)
    janela.geometry("500x400")
    janela.title("Painel principal")

    texto = ctk.CTkLabel(janela, text=f"Bem-vindo, email: {email}")
    texto.pack(pady=10)
    
    texto1 = ctk.CTkLabel(janela, text=f"senha: {senhaa}")
    texto1.pack(pady=0)