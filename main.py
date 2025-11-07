class Agendamento:
    def __init__(self, paciente, medico, data, hora):
        self.paciente = paciente
        self.medico = medico
        self.data = data
        self.hora = hora

    def __str__(self):
        return f"Paciente: {self.paciente} | Médico: {self.medico} | Data: {self.data} | Hora: {self.hora}"


class SistemaAgendamento:
    def __init__(self):
        self.agendamentos = []

    def adicionar_agendamento(self, paciente, medico, data, hora):
        novo = Agendamento(paciente, medico, data, hora)
        self.agendamentos.append(novo)
        print("\n✅ Agendamento criado com sucesso!")

    def listar_agendamentos(self):
        if not self.agendamentos:
            print("\nNenhum agendamento encontrado.")
        else:
            print("\n=== Lista de Agendamentos ===")
            for ag in self.agendamentos:
                print(ag)


def menu():
    print("\n=== Sistema de Agendamento Médico ===")
    print("1 - Criar agendamento")
    print("2 - Listar agendamentos")
    print("0 - Sair")


def main():
    sistema = SistemaAgendamento()

    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "0":
            print("Encerrando sistema... Até logo!")
            break
        elif opcao == "1":
            paciente = input("Nome do paciente: ")
            medico = input("Nome do médico: ")
            data = input("Data (dd/mm/aaaa): ")
            hora = input("Hora (hh:mm): ")
            sistema.adicionar_agendamento(paciente, medico, data, hora)
        elif opcao == "2":
            sistema.listar_agendamentos()
        else:
            print("Opção inválida, tente novamente.")


if __name__ == "__main__":
    main()
