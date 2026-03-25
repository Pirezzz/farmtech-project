import tkinter as tk
from tkinter import messagebox, ttk

# Vetores para armazenar os dados
culturas = ["Milho", "Soja", "Milho"]
lados = [10.0, 8.0, 12.0]
areas = []
insumos = []

def calcular_area(lado):
    return lado * lado

def calcular_insumo(cultura, area):
    if cultura.lower() == "milho":
        quantidade_por_m2 = 2.0
    elif cultura.lower() == "soja":
        quantidade_por_m2 = 1.5
    else:
        quantidade_por_m2 = 0
    return area * quantidade_por_m2

def carregar_dados_iniciais():
    areas.clear()
    insumos.clear()
    for i in range(len(culturas)):
        area = calcular_area(lados[i])
        insumo = calcular_insumo(culturas[i], area)
        areas.append(area)
        insumos.append(insumo)

def limpar_campos():
    combo_cultura.set("")
    entry_lado.delete(0, tk.END)
    entry_posicao.delete(0, tk.END)

def atualizar_lista():
    listbox_dados.delete(0, tk.END)
    if len(culturas) == 0:
        listbox_dados.insert(tk.END, "Nenhum dado cadastrado.")
        return

    for i in range(len(culturas)):
        texto = (
            f"Posição {i} | Cultura: {culturas[i]} | "
            f"Lado: {lados[i]:.2f} m | "
            f"Área: {areas[i]:.2f} m² | "
            f"Insumo: {insumos[i]:.2f} litros"
        )
        listbox_dados.insert(tk.END, texto)

def inserir_dados():
    cultura = combo_cultura.get().strip().lower()
    lado_texto = entry_lado.get().strip()

    if cultura not in ["milho", "soja"]:
        messagebox.showerror("Erro", "Escolha Milho ou Soja.")
        return

    try:
        lado = float(lado_texto)
        if lado <= 0:
            messagebox.showerror("Erro", "O lado deve ser maior que zero.")
            return
    except ValueError:
        messagebox.showerror("Erro", "Digite um valor numérico válido para o lado.")
        return

    area = calcular_area(lado)
    insumo = calcular_insumo(cultura, area)

    culturas.append(cultura.capitalize())
    lados.append(lado)
    areas.append(area)
    insumos.append(insumo)

    atualizar_lista()
    limpar_campos()
    messagebox.showinfo("Sucesso", "Dados inseridos com sucesso.")

def atualizar_dados():
    posicao_texto = entry_posicao.get().strip()
    cultura = combo_cultura.get().strip().lower()
    lado_texto = entry_lado.get().strip()

    try:
        posicao = int(posicao_texto)
    except ValueError:
        messagebox.showerror("Erro", "Digite uma posição válida.")
        return

    if posicao < 0 or posicao >= len(culturas):
        messagebox.showerror("Erro", "Posição inválida.")
        return

    if cultura not in ["milho", "soja"]:
        messagebox.showerror("Erro", "Escolha Milho ou Soja.")
        return

    try:
        lado = float(lado_texto)
        if lado <= 0:
            messagebox.showerror("Erro", "O lado deve ser maior que zero.")
            return
    except ValueError:
        messagebox.showerror("Erro", "Digite um valor numérico válido para o lado.")
        return

    area = calcular_area(lado)
    insumo = calcular_insumo(cultura, area)

    culturas[posicao] = cultura.capitalize()
    lados[posicao] = lado
    areas[posicao] = area
    insumos[posicao] = insumo

    atualizar_lista()
    limpar_campos()
    messagebox.showinfo("Sucesso", "Dados atualizados com sucesso.")

def deletar_dados():
    posicao_texto = entry_posicao.get().strip()

    try:
        posicao = int(posicao_texto)
    except ValueError:
        messagebox.showerror("Erro", "Digite uma posição válida.")
        return

    if posicao < 0 or posicao >= len(culturas):
        messagebox.showerror("Erro", "Posição inválida.")
        return

    culturas.pop(posicao)
    lados.pop(posicao)
    areas.pop(posicao)
    insumos.pop(posicao)

    atualizar_lista()
    limpar_campos()
    messagebox.showinfo("Sucesso", "Dados deletados com sucesso.")

def carregar_selecionado(event):
    selecao = listbox_dados.curselection()
    if not selecao:
        return

    indice = selecao[0]
    if indice >= len(culturas):
        return

    entry_posicao.delete(0, tk.END)
    entry_posicao.insert(0, str(indice))

    combo_cultura.set(culturas[indice])
    entry_lado.delete(0, tk.END)
    entry_lado.insert(0, str(lados[indice]))

# Janela principal
janela = tk.Tk()
janela.title("Sistema de Agricultura Digital - FarmTech")
janela.geometry("900x500")
janela.resizable(False, False)

# Título
label_titulo = tk.Label(
    janela,
    text="Sistema de Agricultura Digital - Milho e Soja",
    font=("Arial", 16, "bold")
)
label_titulo.pack(pady=10)

# Frame dos campos
frame_campos = tk.Frame(janela)
frame_campos.pack(pady=10)

tk.Label(frame_campos, text="Cultura:", font=("Arial", 11)).grid(row=0, column=0, padx=10, pady=5, sticky="e")
combo_cultura = ttk.Combobox(frame_campos, values=["Milho", "Soja"], font=("Arial", 11), state="readonly", width=17)
combo_cultura.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame_campos, text="Lado do terreno (m):", font=("Arial", 11)).grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry_lado = tk.Entry(frame_campos, font=("Arial", 11), width=20)
entry_lado.grid(row=1, column=1, padx=10, pady=5)

tk.Label(frame_campos, text="Posição:", font=("Arial", 11)).grid(row=2, column=0, padx=10, pady=5, sticky="e")
entry_posicao = tk.Entry(frame_campos, font=("Arial", 11), width=20)
entry_posicao.grid(row=2, column=1, padx=10, pady=5)

# Frame dos botões
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=10)

btn_inserir = tk.Button(frame_botoes, text="Inserir", width=15, command=inserir_dados)
btn_inserir.grid(row=0, column=0, padx=8, pady=5)

btn_atualizar = tk.Button(frame_botoes, text="Atualizar", width=15, command=atualizar_dados)
btn_atualizar.grid(row=0, column=1, padx=8, pady=5)

btn_deletar = tk.Button(frame_botoes, text="Deletar", width=15, command=deletar_dados)
btn_deletar.grid(row=0, column=2, padx=8, pady=5)

btn_limpar = tk.Button(frame_botoes, text="Limpar campos", width=15, command=limpar_campos)
btn_limpar.grid(row=0, column=3, padx=8, pady=5)

# Lista de dados
frame_lista = tk.Frame(janela)
frame_lista.pack(pady=10, fill="both", expand=True)

scrollbar = tk.Scrollbar(frame_lista)
scrollbar.pack(side="right", fill="y")

listbox_dados = tk.Listbox(frame_lista, width=120, height=15, font=("Arial", 10), yscrollcommand=scrollbar.set)
listbox_dados.pack(side="left", fill="both", expand=True)
scrollbar.config(command=listbox_dados.yview)

listbox_dados.bind("<<ListboxSelect>>", carregar_selecionado)

# Inicialização
carregar_dados_iniciais()
atualizar_lista()

janela.mainloop()