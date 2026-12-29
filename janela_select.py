import customtkinter as ctk
import smtplib


def abrir_janela(app):
    app.withdraw()

    janela = ctk.CTkToplevel(app)
    janela.geometry("500x400")
    janela.title("Segunda janela")

    def voltar():
        janela.destroy()
        app.deiconify()

    botao = ctk.CTkButton(
        janela,
        text="Iniciar",
        command=voltar, hover_color= "blue"
    )

    botao.pack(pady=50)
