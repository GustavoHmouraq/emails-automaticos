import customtkinter as ctk
from janela_select import abrir_janela

main = ctk.CTk()

main.geometry("500x500")
main._set_appearance_mode("")
main.title("Login")

#Faça login
log = ctk.CTkLabel(main, text= "Faça login")
log.pack(pady = 10)




#Email
email = ctk.CTkEntry(main, placeholder_text= "Email")
email.pack(pady = 10, padx = 10)


#senha
senha = ctk.CTkEntry(main, placeholder_text= "senha")
senha.pack(pady = 10, padx = 10)



#button
button = ctk.CTkButton(main, text= "Iniciar", hover_color= "Green")
button.pack(pady = 10, padx =10)


main.mainloop()
