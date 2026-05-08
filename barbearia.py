import tkinter as tk
from tkinter import messagebox, simpledialog

# Lista de horários (lista aninhada)
horarios = [
    ["09:00", "Livre"],
    ["10:00", "Livre"],
    ["11:00", "Livre"],
    ["14:00", "Livre"],
    ["15:00", "Livre"]
]

# Função para atualizar a tela
def atualizar_lista():
    lista.delete(0, tk.END)
    for h in horarios:
        lista.insert(tk.END, f"{h[0]} - {h[1]}")

# Função de agendamento
def agendar():
    try:
        indice = lista.curselection()[0]
    except:
        messagebox.showwarning("Aviso", "Selecione um horário!")
        return

    # IF (validação)
    if horarios[indice][1] == "Livre":
        nome = simpledialog.askstring("Nome", "Digite seu nome:")
        
        if nome:
            horarios[indice][1] = "Ocupado por " + nome
            atualizar_lista()
    else:
        messagebox.showerror("Erro", "Horário já está ocupado!")

# Criar janela
janela = tk.Tk()
janela.title("Agendamento - Barbearia")
janela.geometry("300x350")

# Título
titulo = tk.Label(janela, text="Agenda do Dia", font=("Arial", 14))
titulo.pack(pady=10)

# Lista de horários
lista = tk.Listbox(janela, font=("Arial", 12))
lista.pack(pady=10, fill=tk.BOTH, expand=True)

# Botão agendar
btn = tk.Button(janela, text="Agendar Horário", command=agendar, bg="green", fg="white")
btn.pack(pady=10)

# Atualizar lista inicial
atualizar_lista()

# Rodar app
janela.mainloop()