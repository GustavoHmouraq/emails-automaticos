import customtkinter as ctk
from janela_select import abrir_janela

app = ctk.CTk()

app.geometry("500x500")
app._set_appearance_mode("")
app.title("Login")


label = ctk.CTkLabel(app,
text="HURRY",
fg_color="transparent",
corner_radius=8,
border_width=1)
label.pack(pady=10)


  
def login():
  
  log = ctk.CTkLabel(app ,
text= "Faça login")
  log.pack(pady = 10)
  
  #Email
  email = ctk.CTkEntry(app ,
placeholder_text= "Email",
corner_radius=8,
border_width=1)
  email.pack(pady = 10, padx = 10)
  
  senha = ctk.CTkEntry(app,
  placeholder_text= "senha", 
  corner_radius=8, 
  border_width=1)
  senha.pack(pady = 10,padx = 10)
  
  def salvar():
    
    
    abrir_janela(app, emaill, senhaa)
    
  #button
  button = ctk.CTkButton(app,
  text= "Iniciar"
  ,fg_color= "#FFFF00"
  , hover_color= "Green",
  text_color= "black"
  ,command = lambda: abrir_janela(app,email.get(), senha.get()))
  button.pack(pady = 10, padx =10)


    
  
  

login()
  




app.mainloop()
