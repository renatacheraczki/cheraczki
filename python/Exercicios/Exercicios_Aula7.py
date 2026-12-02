class Tarefa:
    def __init__(self, descricao):
        self.descricao = descricao
        self.concluida = "Pendente"

    def resumo(self):
        print(f"{self.descricao} - {self.concluida}")

    def concluir(self):
        if self.concluida == "Concluída":
            return "Tarefa já concluída"

        self.concluida = "Concluída"
        return "Tarefa concluída com sucesso"
    
tarefa1 = Tarefa("Aprender Python")
tarefa1.resumo()
print(tarefa1.concluir())
tarefa1.resumo()