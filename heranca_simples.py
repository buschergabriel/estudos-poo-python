# Exemplo prático da Habilidade H1: Herança Simples
# A classe 'Gerente' herda da classe 'Funcionario',
# o que permite que objetos 'Gerente' utilizem métodos
# definidos em 'Funcionario', como o .exibir_dados().

class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario
        print(f"--- Construtor do Funcionário {self.nome} chamado ---")

    def exibir_dados(self):
        """Método que pode ser herdado por qualquer classe filha."""
        print(f"Nome: {self.nome}")
        print(f"Salário: R$ {self.salario:.2f}")

class Gerente(Funcionario):
    pass

if __name__ == "__main__":
    print(">>> Criando um objeto Funcionario...")
    func1 = Funcionario("João Silva", 3000.00)
    func1.exibir_dados()

    print("\n>>> Criando um objeto Gerente...")
    gerente1 = Gerente("Ana Costa", 7000.00)

    print("\n--- Exibindo dados do Gerente (usando método herdado) ---")
    gerente1.exibir_dados()