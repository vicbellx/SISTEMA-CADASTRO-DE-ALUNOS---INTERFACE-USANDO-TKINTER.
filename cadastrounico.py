from tkinter import *
from tkinter import messagebox

class SistemaCadastro:

    def __init__(self, master):

        self.master = master
        self.master.title("Sistema de Cadastro")
        self.master.geometry("600x500")
        self.master.configure(bg="#F9BA96")

        self.titulo = Label(
            master,
            text="Cadastro dos Estudantes do 3°Ds ",
            font=("Consolas", 20, "bold"),
            bg="#F9BA96",
            fg="#000000"
        )
        self.titulo.pack(pady=20)

        self.frame_form = Frame(master, bg="#FFF2DF", bd=2,
relief="solid")
        self.frame_form.pack(pady=10, padx=20, fill="x")

        self.lbl_nome = Label(
            self.frame_form,
            text="Nome:",
            font=("Cascadia Code", 12),
            bg="#FFF2DF"
        )
        self.lbl_nome.grid(row=0, column=0, padx=10, pady=10)

        self.entry_nome = Entry(
            self.frame_form,
            font=(" Cascadia Code", 12),
            width=30
        )
        self.entry_nome.grid(row=0, column=1, padx=10)

        self.lbl_idade = Label(
            self.frame_form,
            text="Idade:",
            font=(" Cascadia Code", 12),
            bg="#FFF2DF"
        )
        self.lbl_idade.grid(row=1, column=0, padx=10, pady=10)

        self.entry_idade = Entry(
            self.frame_form,
            font=(" Cascadia Code", 12),
            width=30
        )
        self.entry_idade.grid(row=1, column=1)

        self.lbl_curso = Label(
            self.frame_form,
            text="Curso:",
            font=(" Cascadia Code", 12),
            bg="#FFF2DF"
        )
        self.lbl_curso.grid(row=2, column=0, padx=10, pady=10)

        self.entry_curso = Entry(
            self.frame_form,
            font=(" Cascadia Code", 12),
            width=30
        )
        self.entry_curso.grid(row=2, column=1)

        self.frame_botoes = Frame(master, bg="#F9BA96")
        self.frame_botoes.pack(pady=15)

        self.btn_cadastrar = Button(
            self.frame_botoes,
            text="Cadastrar",
            font=("Lucida Console", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            width=15,
            command=self.cadastrar
        )
        self.btn_cadastrar.grid(row=0, column=0, padx=10)

        self.btn_limpar = Button(
            self.frame_botoes,
            text="Limpar",
            font=("Lucida Console", 12, "bold"),
            bg="#f44336",
            fg="white",
            width=15,
            command=self.limpar
        )
        self.btn_limpar.grid(row=0, column=1, padx=10)

        self.lista = Listbox(
            master,
            font=("Arial", 11),
            width=70,
            height=10,
            bg="#FFF2DF",
        )
        self.lista.pack(pady=20)

    def cadastrar(self):

        nome = self.entry_nome.get()
        idade = self.entry_idade.get()
        curso = self.entry_curso.get()

        if nome == "" or idade == "" or curso == "":
            messagebox.showwarning(
                "Atenção",
                "Preencha todos os campos!"
            )
        else:
            texto = f"Nome: {nome} | Idade: {idade} | Curso: {curso}"

            self.lista.insert(END, texto)

            messagebox.showinfo(
                "Sucesso",
                "Aluno cadastrado!"
            )

            self.limpar()

    def limpar(self):

        self.entry_nome.delete(0, END)
        self.entry_idade.delete(0, END)
        self.entry_curso.delete(0, END)

root = Tk()
SistemaCadastro(root)

root.mainloop()