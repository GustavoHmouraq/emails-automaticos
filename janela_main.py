import customtkinter as ctk
from janela_select import abrir_janela

app = ctk.CTk()

app.geometry("500x500")
app._set_appearance_mode("")
app.title("Login")

#Faça login
log = ctk.CTkLabel(app , text= "Faça login")
log.pack(pady = 10)




#Email
email = ctk.CTkEntry(app , placeholder_text= "Email")
email.pack(pady = 10, padx = 10)


#senha
senha = ctk.CTkEntry(app, placeholder_text= "senha")
senha.pack(pady = 10, padx = 10)



#button
button = ctk.CTkButton(app, text= "Iniciar", hover_color= "Green", command = lambda: abrir_janela(app))
button.pack(pady = 10, padx =10)


app.mainloop()
