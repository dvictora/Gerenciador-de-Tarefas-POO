# Aluno: David Victor Ferreira Soares
# Materia : Linguagens e Técnicas de Programação 1

#------------------ classes de agregação --------------
class Usuario:
    def __init__(self, nome, email, id_usuario):
        self._nome = nome
        self._email = email
        self.__id = id_usuario  # privado, só com get

    def get_nome(self):
        return self._nome

    def set_nome(self, nome):
        self._nome = nome

    def get_email(self):
        return self._email

    def set_email(self, email):
        self._email = email

    def get_id(self):
        return self.__id


class Categoria:
    def __init__(self, nome, descricao):
        self._nome = nome
        self._descricao = descricao

    def get_nome(self):
        return self._nome

    def set_nome(self, nome):
        self._nome = nome

    def get_descricao(self):
        return self._descricao

    def set_descricao(self, descricao):
        self._descricao = descricao

# ----------------- classe de composição criada dentre da classe base ----------------
class Prazo:
    def __init__(self, dia, mes, ano):
        self._dia = dia
        self._mes = mes
        self._ano = ano

    def get_dia(self):
        return self._dia

    def set_dia(self, dia):
        self._dia = dia

    def get_mes(self):
        return self._mes

    def set_mes(self, mes):
        self._mes = mes

    def get_ano(self):
        return self._ano

    def set_ano(self, ano):
        self._ano = ano

    # apenas valida o dia, mes e ano, sem considerar meses com menos de 31 dias ou como mês de fevereiro
    def prazo_valido(self):
        return 1 <= self._dia <= 31 and 1 <= self._mes <= 12 and self._ano >= 1

# ----------- outra classe de composição criada dentre da classe base, mas com relação um para muitos -----------
class Subtarefa:
    def __init__(self, titulo):
        self._titulo = titulo
        self._concluida = False

    def get_titulo(self):
        return self._titulo

    def set_titulo(self, titulo):
        self._titulo = titulo

    def get_concluida(self):
        return self._concluida

    def set_concluida(self, concluida):
        self._concluida = concluida


# ---------------- CLASSE BASE as classes filho herdam daqui----------------
class Tarefa:
    def __init__(self, titulo, prioridade, status, usuario, categoria, dia, mes, ano):
        self._titulo = titulo
        self._prioridade = prioridade
        self._status = status
        self._usuario = usuario             # agregação
        self._categoria = categoria         # agregação
        self._prazo = Prazo(dia, mes, ano)  # composição um para um
        self._horas = []                    # lista de valores simples
        self._subtarefas = []               # composição um para muitos

    def get_titulo(self):
        return self._titulo

    def set_titulo(self, titulo):
        self._titulo = titulo

    def get_prioridade(self):
        return self._prioridade

    def set_prioridade(self, prioridade):
        self._prioridade = prioridade

    def get_status(self):
        return self._status

    def set_status(self, status):
        self._status = status

    def get_usuario(self):
        return self._usuario

    def set_usuario(self, usuario):
        self._usuario = usuario

    def get_categoria(self):
        return self._categoria

    def set_categoria(self, categoria):
        self._categoria = categoria

    def get_prazo(self):
        return self._prazo

    # método privado para validar a prioridade, necessário usar o super() para nas subclasses 
    def __prioridade_valida(self):
        return 1 <= self._prioridade <= 3

    def concluir(self):
        if self.__prioridade_valida():
            self._status = "Concluída"
            return "Tarefa concluída!"
        return "Prioridade inválida, não foi possível concluir."

    # método de polimorfismo, vai ser sobrescrito nas subclasses
    def tipo(self):
        return "Tarefa comum"

    # outro método de polimorfismo, vai ser sobrescrito nas subclasses
    def calcular_pontos(self):
        return self._prioridade * 10

    def get_horas(self):
        return self._horas

    def adicionar_horas(self, horas):
        if horas > 0:
            self._horas.append(horas)
            return True
        return False

    def total_horas(self):
        total = 0
        for h in self._horas:
            total += h
        return total

    #len = "length" (comprimento)
    def media_horas(self):
        if len(self._horas) == 0:
            return 0
        return self.total_horas() / len(self._horas)

    def get_subtarefas(self):
        return self._subtarefas

    def adicionar_subtarefa(self, titulo):
        sub = Subtarefa(titulo)  # criada aqui dentro: composição
        self._subtarefas.append(sub)


# ---------------- SUBCLASSES ----------------
class TarefaUrgente(Tarefa):
    def __init__(self, titulo, prioridade, status, usuario, categoria, dia, mes, ano, motivo):
        super().__init__(titulo, prioridade, status, usuario, categoria, dia, mes, ano)
        self._motivo = motivo

    def get_motivo(self):
        return self._motivo

    def set_motivo(self, motivo):
        self._motivo = motivo

    def tipo(self):
        return "Tarefa urgente (motivo: " + self._motivo + ")"

    def calcular_pontos(self):
        return super().calcular_pontos() + 50


class TarefaRecorrente(Tarefa):
    def __init__(self, titulo, prioridade, status, usuario, categoria, dia, mes, ano, frequencia_dias):
        super().__init__(titulo, prioridade, status, usuario, categoria, dia, mes, ano)
        self._frequencia_dias = frequencia_dias
        self._vezes_concluida = 0

    def get_frequencia_dias(self):
        return self._frequencia_dias

    def set_frequencia_dias(self, frequencia_dias):
        self._frequencia_dias = frequencia_dias

    def get_vezes_concluida(self):
        return self._vezes_concluida

    def set_vezes_concluida(self, vezes):
        self._vezes_concluida = vezes

    def tipo(self):
        return "Tarefa recorrente (a cada " + str(self._frequencia_dias) + " dias)"

    def concluir(self):
        resultado = super().concluir()
        if self.get_status() == "Concluída":
            self._vezes_concluida += 1
            self.set_status("Pendente")  # volta a ficar pendente para a próxima vez
            return resultado + " Reagendada para daqui a " + str(self._frequencia_dias) + " dias."
        return resultado

    def calcular_pontos(self):
        return super().calcular_pontos() + 2 * self._vezes_concluida


# ---------------- PROJETO recebes as tarefas    ----------------
class Projeto:
    def __init__(self, nome, descricao):
        self._nome = nome
        self._descricao = descricao
        self._tarefas = []  # guarda Tarefa, TarefaUrgente e TarefaRecorrente

    def get_nome(self):
        return self._nome

    def set_nome(self, nome):
        self._nome = nome

    def get_descricao(self):
        return self._descricao

    def set_descricao(self, descricao):
        self._descricao = descricao

    def get_tarefas(self):
        return self._tarefas

    def adicionar_tarefa(self, tarefa):        # agregação
        self._tarefas.append(tarefa)

    def buscar_tarefa(self, titulo):
        for t in self._tarefas:
            if t.get_titulo().lower() == titulo.lower():
                return t
        return None

    def remover_tarefa(self, titulo):
        tarefa = self.buscar_tarefa(titulo)
        if tarefa is not None:
            self._tarefas.remove(tarefa)
            return True
        return False

    def total_horas(self):                      # delegação, o projeto não calcula sozinho.
        total = 0                               # Pede de cada tarefa o total de horas e soma.
        for t in self._tarefas:
            total += t.total_horas()
        return total

    def tarefas_por_status(self, status):       # filtro: devolve nova lista
        filtradas = []
        for t in self._tarefas:
            if t.get_status() == status:
                filtradas.append(t)
        return filtradas

    def contar_prioridade(self, prioridade):    # contagem com condição
        cont = 0
        for t in self._tarefas:
            if t.get_prioridade() == prioridade:
                cont += 1
        return cont

    def total_pontos(self):                     # polimorfismo
        total = 0
        for t in self._tarefas:
            total += t.calcular_pontos()
        return total

    def concluir_todas(self):                   # polimorfismo
        mensagens = []
        for t in self._tarefas:
            mensagens.append(t.get_titulo() + ": " + t.concluir())
        return mensagens


if __name__ == "__main__":
    print("--- Cadastro do Projeto ---")
    nome_projeto = input("Digite o nome do projeto: ")
    descricao_projeto = input("Digite a descrição do projeto: ")
    projeto = Projeto(nome_projeto, descricao_projeto)

    # 1. Laço para criar tarefas de tipos diferentes (while = "enquanto")
    while True:
        print("\n--- Cadastro de Nova Tarefa ---")
        print("Tipos: 1 - Comum | 2 - Urgente | 3 - Recorrente")
        tipo = int(input("Escolha o tipo da tarefa de 1 a 3: "))

        nome = input("Digite o nome do usuário: ")
        email = input("Digite o e-mail do usuário: ")
        id_usuario = int(input("Digite o ID do usuário (número inteiro): "))
        usuario = Usuario(nome, email, id_usuario)

        nome_categoria = input("Digite o nome da categoria (ex: Trabalho, Estudo, Pessoal, Saúde): ")
        descricao_categoria = input("Digite a descrição da categoria(ex: Atividades sobre listas de LTP1): ")
        categoria = Categoria(nome_categoria, descricao_categoria)

        titulo = input("Digite o título da tarefa: ")
        prioridade = int(input("Digite a prioridade da tarefa (1, 2 ou 3): "))
        status = input("Digite o status inicial da tarefa (ex: Pendente, Em Andamento, Incompleta): ")

        while True:
            dia = int(input("Digite o dia de 1 a 31 do prazo: "))
            mes = int(input("Digite o mês de 1 a 12 do prazo: "))
            ano = int(input("Digite o ano do prazo: "))

            prazo = Prazo(dia, mes, ano)

            if prazo.prazo_valido():
                break

            print("Aviso: dia, mês ou ano inválido. Digite novamente.")

        if tipo == 2:
            motivo = input("Digite o motivo da urgência: ")
            tarefa = TarefaUrgente(titulo, prioridade, status, usuario, categoria, dia, mes, ano, motivo)
        elif tipo == 3:
            frequencia = int(input("Digite a frequência (em dias): "))
            tarefa = TarefaRecorrente(titulo, prioridade, status, usuario, categoria, dia, mes, ano, frequencia)
        else:
            tarefa = Tarefa(titulo, prioridade, status, usuario, categoria, dia, mes, ano)


        qtd_registros = int(input("Quantos registros de horas deseja adicionar para esta tarefa? "))
        for i in range(qtd_registros):
            horas_trabalhadas = float(input("Digite as horas do registro " + str(i + 1) + ": "))
            if not tarefa.adicionar_horas(horas_trabalhadas):
                print("Valor inválido! As horas devem ser maiores que zero.")

        qtd_subtarefas = int(input("Quantas subtarefas deseja adicionar para esta tarefa? "))
        for i in range(qtd_subtarefas):
            titulo_sub = input("Digite o título da subtarefa " + str(i + 1) + ": ")
            tarefa.adicionar_subtarefa(titulo_sub)

        projeto.adicionar_tarefa(tarefa)

        continuar = input("\nDeseja cadastrar outra tarefa? (s/n): ").strip().lower()
        if continuar != "s":
            break

    # 2. Listagem das tarefas usando apenas getters
    print("\n================ TAREFAS DO PROJETO:", projeto.get_nome(), "================")
    for t in projeto.get_tarefas():
        print("Tipo:", t.tipo())
        print("Título:", t.get_titulo())
        print("Usuário:", t.get_usuario().get_nome(), "| E-mail:", t.get_usuario().get_email(), "| ID:", t.get_usuario().get_id())
        print("Categoria:", t.get_categoria().get_nome(), "-", t.get_categoria().get_descricao())
        print("Prioridade:", t.get_prioridade())
        print("Status:", t.get_status())
        print("Prazo:", t.get_prazo().get_dia(), "/", t.get_prazo().get_mes(), "/", t.get_prazo().get_ano())
        print("Registros de horas:", t.get_horas())
        print("Total de horas:", t.total_horas(), "| Média:", round(t.media_horas(), 2))

        subtarefas = t.get_subtarefas()
        if len(subtarefas) > 0:
            print("Subtarefas:")
            for s in subtarefas:
                if s.get_concluida():
                    status_sub = "Já foi concluída"
                else:
                    status_sub = "Ainda não foi concluída"
                print("  -", s.get_titulo(), "| Status:", status_sub)
        else:
            print("Subtarefas: Nenhuma")
        print("⨝" * 50) # Unicodes utilizaveis ⫗ ⧑ ≡ ≌ 🢫🢪 ⤄

    # 3. Resultados dos métodos do projeto (delegação, filtro e contagem)
    print("\n================ RESUMO DO PROJETO ================")
    print("Total de horas do projeto:", projeto.total_horas())

    status_filtro = input("Digite um status para filtrar as tarefas: ").strip()
    filtradas = projeto.tarefas_por_status(status_filtro)
    print("Tarefas com status '" + status_filtro + "':", len(filtradas))
    for t in filtradas:
        print("  -", t.get_titulo())

    prioridade_filtro = int(input("Digite uma prioridade para contar (1, 2 ou 3): "))
    print("Tarefas com prioridade", prioridade_filtro, ":", projeto.contar_prioridade(prioridade_filtro))

    # 4. Polimorfismo: pontos e conclusão de cada tipo de tarefa
    print("\n================ POLIMORFISMO ================")
    for t in projeto.get_tarefas():
        print(t.get_titulo(), "-", t.tipo(), "->", t.calcular_pontos(), "pontos")
    print("Total de pontos do projeto:", projeto.total_pontos())

    print("\nConcluindo todas as tarefas:")
    for mensagem in projeto.concluir_todas():
        print(mensagem)
    print("Total de pontos após conclusão:", projeto.total_pontos())

    # 5. Busca
    print("\n================ BUSCA DE TAREFA ================")
    titulo_busca = input("Digite o título da tarefa que deseja buscar: ").strip()
    tarefa_encontrada = projeto.buscar_tarefa(titulo_busca)

    if tarefa_encontrada is not None:
        print("\nTarefa encontrada!")
        print("Tipo:", tarefa_encontrada.tipo())
        print("Título:", tarefa_encontrada.get_titulo())
        print("Responsável:", tarefa_encontrada.get_usuario().get_nome())
        print("Status:", tarefa_encontrada.get_status())
        print("Total de horas trabalhadas:", tarefa_encontrada.total_horas())
    else:
        print("\nNenhuma tarefa encontrada com o título:", titulo_busca)

    # 6. Remoção
    print("\n================ REMOVER TAREFA ================")
    titulo_remover = input("Digite o título da tarefa que deseja remover: ").strip()
    if projeto.remover_tarefa(titulo_remover):
        print("Tarefa removida com sucesso do projeto!")
    else:
        print("Tarefa não encontrada no projeto. Nada foi removido.")

    print("\nTarefas restantes no projeto:")
    for t in projeto.get_tarefas():
        print("  -", t.get_titulo())
