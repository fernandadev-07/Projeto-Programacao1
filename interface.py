import tkinter as tk
from tkinter import messagebox, simpledialog
import os

# ======================== ESTILO GLOBAL ========================
BG_PRINCIPAL = "#1a002b"      # Roxo escuro elegante
BG_CARD = "#2d004d"           # Roxo mais claro para cards
FG_TEXTO = "#e5d4ff"          # Lilás claro
BOTAO_BG = "#7a15ff"          # Roxo vibrante
BOTAO_BG_HOVER = "#6a0fe0"
BOTAO_TEXTO = "white"
FONT_PADRAO = ("Arial", 12)
FONT_TITULO = ("Arial", 18, "bold")

# ======================== FUNÇÃO DE HOVER ========================
def aplicar_hover(botao):
    botao.bind("<Enter>", lambda e: botao.config(bg=BOTAO_BG_HOVER))
    botao.bind("<Leave>", lambda e: botao.config(bg=BOTAO_BG))

# ======================== TELA PRINCIPAL ========================
class EstacionamentoGUI:
    def __init__(self, root, preco_inicial=10, preco_por_hora=5, arquivo="veiculos.txt"):
        self.root = root
        self.root.title("Estacionamento - Interface Gráfica")
        self.root.geometry("400x420")
        self.root.configure(bg=BG_PRINCIPAL)

        self.preco_inicial = preco_inicial
        self.preco_por_hora = preco_por_hora
        self.arquivo = arquivo

        if not os.path.exists(self.arquivo):
            with open(self.arquivo, "w"):
                pass

        frame = tk.Frame(root, padx=25, pady=25, bg=BG_CARD)
        frame.pack(pady=40)

        titulo = tk.Label(frame, text="Painel do Estacionamento", font=FONT_TITULO, fg=FG_TEXTO, bg=BG_CARD)
        titulo.pack(pady=10)

        botoes = [
            ("Adicionar Veículo", self.adicionar),
            ("Remover Veículo", self.remover),
            ("Listar Veículos", self.listar),
            ("Atualizar Placa", self.atualizar),
            ("Sair", root.quit)
        ]

        for texto, comando in botoes:
            b = tk.Button(frame, text=texto, font=FONT_PADRAO, width=22,
                          bg=BOTAO_BG, fg=BOTAO_TEXTO, activebackground=BOTAO_BG_HOVER,
                          command=comando)
            b.pack(pady=6)
            aplicar_hover(b)

    def ler_veiculos(self):
        with open(self.arquivo, "r") as f:
            return [v.strip() for v in f.readlines()]

    def salvar_veiculos(self, lista):
        with open(self.arquivo, "w") as f:
            f.writelines(v + "\n" for v in lista)

    def adicionar(self):
        placa = simpledialog.askstring("Adicionar", "Digite a placa:")
        if not placa:
            return
        placa = placa.upper()

        veiculos = self.ler_veiculos()
        if placa in veiculos:
            messagebox.showwarning("Aviso", "Veículo já existe!")
            return

        with open(self.arquivo, "a") as f:
            f.write(placa + "\n")
        messagebox.showinfo("Sucesso", "Veículo adicionado!")

    def remover(self):
        placa = simpledialog.askstring("Remover", "Digite a placa:")
        if not placa:
            return
        placa = placa.upper()

        veiculos = self.ler_veiculos()
        if placa not in veiculos:
            messagebox.showerror("Erro", "Veículo não encontrado!")
            return

        horas = simpledialog.askfloat("Horas", "Digite o tempo (horas):")
        if horas is None:
            return

        total = self.preco_inicial + self.preco_por_hora * horas
        messagebox.showinfo("Pagamento", f"Total: R$ {total:.2f}")

        veiculos.remove(placa)
        self.salvar_veiculos(veiculos)
        messagebox.showinfo("Sucesso", "Veículo removido!")

    def listar(self):
        veiculos = self.ler_veiculos()
        if not veiculos:
            messagebox.showinfo("Lista", "Nenhum veículo cadastrado.")
            return

        messagebox.showinfo("Veículos", "\n".join(veiculos))

    def atualizar(self):
        atual = simpledialog.askstring("Atualizar", "Placa atual:")
        if not atual:
            return
        atual = atual.upper()

        veiculos = self.ler_veiculos()
        if atual not in veiculos:
            messagebox.showerror("Erro", "Veículo não encontrado!")
            return

        nova = simpledialog.askstring("Nova Placa", "Digite a nova placa:")
        if not nova:
            return
        nova = nova.upper()

        index = veiculos.index(atual)
        veiculos[index] = nova
        self.salvar_veiculos(veiculos)
        messagebox.showinfo("Sucesso", "Placa atualizada!")

# ======================== LOGIN ========================
class LoginScreen:
    def __init__(self, root, on_success):
        self.root = root
        self.on_success = on_success
        self.root.title("Login - Estacionamento")
        self.root.geometry("350x320")
        self.root.configure(bg=BG_PRINCIPAL)

        frame = tk.Frame(root, padx=25, pady=25, bg=BG_CARD)
        frame.pack(pady=40)

        title = tk.Label(frame, text="Acesso ao Sistema", font=FONT_TITULO, fg=FG_TEXTO, bg=BG_CARD)
        title.pack(pady=10)

        tk.Label(frame, text="Usuário", fg=FG_TEXTO, bg=BG_CARD, font=FONT_PADRAO).pack(anchor="w")
        self.usuario = tk.Entry(frame, font=FONT_PADRAO, width=25)
        self.usuario.pack(pady=5)

        tk.Label(frame, text="Senha", fg=FG_TEXTO, bg=BG_CARD, font=FONT_PADRAO).pack(anchor="w")
        self.senha = tk.Entry(frame, show="*", font=FONT_PADRAO, width=25)
        self.senha.pack(pady=5)

        b = tk.Button(frame, text="Entrar", font=FONT_PADRAO, bg=BOTAO_BG, fg=BOTAO_TEXTO,
                      width=20, activebackground=BOTAO_BG_HOVER, command=self.login)
        b.pack(pady=15)
        aplicar_hover(b)

    def login(self):
        if self.usuario.get() == "admin" and self.senha.get() == "123":
            self.root.destroy()
            main = tk.Tk()
            EstacionamentoGUI(main)
            main.mainloop()
        else:
            messagebox.showerror("Erro", "Usuário ou senha incorretos!")

# ======================== EXECUTAR ========================
if __name__ == "__main__":
    login_root = tk.Tk()
    LoginScreen(login_root, None)
    login_root.mainloop()
