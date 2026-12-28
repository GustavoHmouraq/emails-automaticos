import customtkinter as ctk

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
        text="Voltar",
        command=voltar
    )

    botao.pack(pady=50)
