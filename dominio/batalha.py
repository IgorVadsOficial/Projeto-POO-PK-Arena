from treinador import *
from pokemon import *
from habilidades import *
from itens import *
import random

class Batalha:
    def __init__(
        self,
        turnos: int,
        participantes: list[Treinador],
        pokemons_ativos: list[Pokemon],
        atacante_atual: Treinador,
        finalizada: bool,
    ):

        # Verifica e avisa se tem a quantidade certa de treinadores.
        if len(participantes) != 2:
            raise ValueError("Deve ter exatamente dois treinadores.")

        # Verifica e avisa se tem a quantidade certa de pokemons ativos.
        if len(pokemons_ativos) != 2:
            raise ValueError("Deve haver um Pokémon ativo para cada treinador.")
        
        # Verifica e avisa se o treinador está na batalha atual.
        if atacante_atual not in participantes:
            raise ValueError("O treinador atual deve participar da batalha.")
        
        # Verifica se cada Pokémon ativo pertence à equipe do treinador correspondente.
        for i, treinador in enumerate(participantes):
            pokemon = pokemons_ativos[i]

            if pokemon not in treinador.pokemons:
                raise ValueError("O Pokémon ativo não pertence à equipe.")
            
             # Verifica se o Pokémon ativo está nocauteado.
            if pokemon.nocauteado or pokemon.hp <= 0:
                raise ValueError("O Pokémon ativo está nocauteado.")

            treinador.selecionar_pokemon(pokemon)

        self.__turnos = turnos
        self.__participantes = participantes
        self.__pokemons_ativos = pokemons_ativos
        self.__turno_atual = atacante_atual
        self.__finalizada = finalizada
        self.__vencedor = None

        # Primeiro treinador: jogador.
        # Segundo treinador: adversário controlado pelo computador.
        self.__jogador = participantes[0]
        self.__adversario = participantes[1]

    @property
    def turnos(self):
        return self.__turnos

    @property
    def participantes(self):
        return self.__participantes

    @property
    def pokemons_ativos(self):
        return self.__pokemons_ativos

    @property
    def atacante_atual(self):
        return self.__turno_atual

    @property
    def finalizada(self):
        return self.__finalizada

    @property
    def vencedor(self):
        return self.__vencedor
    
    # Executa o fluxo principal da batalha, alternando os turnos até definir um vencedor.
    def iniciar_batalha(self):

        # Inicializa como turno um e o status de finalizada como falso.
        self.__turnos = 1
        self.__finalizada = False

        print("\n================================")
        print("       BATALHA POKÉMON!")
        print("================================")

        # No inicio do loop verifica se a partida foi finalizada.
        while not self.__finalizada:

            # Informa turno atual da partida.
            print(f"\n========== TURNO {self.__turnos} ==========")

            # Mostra os dados dos dois participantes.
            self.mostrar_status()

            # Compara as equipes dos participantes e define o vencedor e o fim da batalha.
            self.verificar_vencedor()

            if self.__finalizada:
                break

            if self.__turno_atual == self.__jogador:
                self.turno_jogador()  # Exibe o menu de ações do jogador e repete até ele atacar, trocar, usar item ou desistir.

            else:
                self.turno_adversario()  # Faz o adversário escolher automaticamente uma habilidade ou trocar de Pokémon.

            # Verifica se houve um vencedor depois do turno do adversário.
            if not self.__finalizada:
                self.verificar_vencedor()

            # Alterna o treinador que realizará a próxima ação.
            if not self.__finalizada:

                if self.__turno_atual == self.__jogador:
                    self.__turno_atual = self.__adversario
                else:
                    self.__turno_atual = self.__jogador
                    self.__turnos += 1

        # Exibe o encerramento da batalha, o vencedor e o total de turnos realizados.
        self.finalizar_batalha()

    # Mostra na tela o estado dos treinadores, dos Pokémon ativos e das equipes.
    def mostrar_status(self):

        print("\n----------- STATUS -----------")

        for treinador in self.__participantes:

            pokemon = treinador.pokemon_atual

            print(f"\nTreinador: {treinador.nome}")
            print(f"Pokémon: {pokemon.nome}")
            print(f"HP: {pokemon.hp}/{pokemon.hp_maximo}")

            print("Equipe:")

            for p in treinador.pokemons:
                if p.nocauteado or p.hp <= 0:
                    estado = "Nocauteado"
                else:
                    estado = f"{p.hp}/{p.hp_maximo} HP"

                print(f" - {p.nome}: {estado}")

        print("------------------------------")

    # Verifica se um treinador ainda possui algum Pokémon vivo e não nocauteado.
    def treinador_tem_pokemons(self, treinador):

        for pokemon in treinador.pokemons:
            # Se o treinador ainda tiver um pokémon usavel(não nocauteado) retorna verdadeiro.
            if pokemon.hp > 0 and not pokemon.nocauteado:
                return True

        return False

    # Compara as equipes dos participantes e define o vencedor e o fim da batalha.
    def verificar_vencedor(self):

        for treinador in self.__participantes:
            # Se um dos treinadores tiver com toda a sua equipe nocauteada o oponente recebe a vitoria, finaliza a partida e retorna o vencedor.
            if not self.treinador_tem_pokemons(treinador):

                if treinador == self.__jogador:
                    self.__vencedor = self.__adversario
                else:
                    self.__vencedor = self.__jogador

                self.__finalizada = True

                return self.__vencedor

        return None

    # Exibe o menu de ações do jogador e repete até ele atacar, trocar, usar item ou desistir.
    def turno_jogador(self):

        treinador = self.__jogador

        while not self.__finalizada:

            print(f"\nTurno de {treinador.nome}")
            print(f"Pokémon atual: {treinador.pokemon_atual.nome}")

            print("\n1 - Atacar")
            print("2 - Trocar Pokémon")
            print("3 - Usar item")
            print("4 - Desistir")

            escolha = input("\nEscolha uma ação: ")

            if escolha == "1":

                if self.selecionar_habilidade(treinador):
                    return

            elif escolha == "2":

                if self.selecionar_troca(treinador):
                    return

            elif escolha == "3":

                if self.selecionar_item(treinador):
                    return

            elif escolha == "4":

                print(f"\n{treinador.nome} desistiu da batalha!")

                self.__vencedor = self.__adversario
                self.__finalizada = True

                return

            else:
                print("Opção inválida!")

    # Lista as habilidades do Pokémon ativo e valida a habilidade escolhida pelo treinador.
    def selecionar_habilidade(self, treinador):

        pokemon = treinador.pokemon_atual

        print("\n======= HABILIDADES =======")

        for i, habilidade in enumerate(pokemon.habilidades):

            print(
                f"{i + 1} - {habilidade.nome} "
                f"(PP: {habilidade.pp_atual}/{habilidade.pp_maximo})"
            )

        entrada = input("\nEscolha uma habilidade: ")
        
        
        # Verifica se o usúario digitou um número.
        if not entrada.isdigit():
            print("Digite um número válido!")
            return False

        escolha = int(entrada) - 1
        
        
        # Verifica se a escolha é um número válido.
        if escolha < 0 or escolha >= len(pokemon.habilidades):
            print("Habilidade inválida!")
            return False

        habilidade = pokemon.habilidades[escolha]

        # Verifica se pp suficiente para executar a habilidade.
        if habilidade.pp_atual < habilidade.pp_custo:
            print("PP insuficiente!")
            return False

        # Só se passar pelas verificações acontece a ação.
        return self.executar_ataque(habilidade)

    # Executa uma habilidade escolhida, aplicando-a ao alvo correto e gastando o PP necessário.
    def executar_ataque(self, habilidade):

        # O primeiro Pokémon pega a vez de atacar, e o outro recebe o golpe.
        if self.__turno_atual == self.__jogador:
            atacante = self.__jogador.pokemon_atual
            defensor = self.__adversario.pokemon_atual
        else:
            atacante = self.__adversario.pokemon_atual
            defensor = self.__jogador.pokemon_atual

        # Verifica se o Pokémon atacante está nocauteado.
        if atacante.nocauteado or atacante.hp <= 0:
            print("Este Pokémon está nocauteado!")
            return False

        # Verifica se o Pokémon defensor está nocauteado.
        if defensor.nocauteado or defensor.hp <= 0:
            print("O Pokémon adversário está nocauteado!")
            return False

        # Confere se o Pokémon tem essa habilidade escolhida.
        if habilidade not in atacante.habilidades:
            print("Este Pokémon não possui essa habilidade!")
            return False

        # Confere se ainda existe PP de golpe para usar.
        if habilidade.pp_atual < habilidade.pp_custo:
            print("PP insuficiente!")
            return False

        # Mostra na tela o golpe escolhido pelo atacante.
        print(f"\n{atacante.nome} usou {habilidade.nome}!")

        # Habilidades de cura devem beneficiar o próprio Pokémon.
        if habilidade.categoria == "cura":
            atacante.atacar(habilidade, atacante)
        else:
            atacante.atacar(habilidade, defensor)

        # Se o defensor foi nocauteado pelo golpe, verifica vencedor ou chama o próximo Pokémon.
        if defensor.nocauteado:
            print(f"\n{defensor.nome} foi nocauteado!")

            self.verificar_vencedor()

            if not self.__finalizada:
                for treinador in self.__participantes:
                    if defensor in treinador.pokemons:
                        self.preparar_proximo_pokemon(treinador)
                        break

        return True

    # Lista todos os Pokémon da equipe e permite ao treinador escolher um substituto.
    def selecionar_troca(self, treinador):

        print("\n======= EQUIPE =======")

        for i, pokemon in enumerate(treinador.pokemons):
            if pokemon.nocauteado or pokemon.hp <= 0:
                estado = "Nocauteado"
            else:
                estado = "Disponível"

            print(f"{i + 1} - {pokemon.nome} ({estado})")

        entrada = input("\nEscolha um Pokémon: ")

        if not entrada.isdigit():
            print("Digite um número válido!")
            return False

        escolha = int(entrada) - 1

        if escolha < 0 or escolha >= len(treinador.pokemons):
            print("Escolha inválida!")
            return False

        novo = treinador.pokemons[escolha]

        return self.trocar_pokemon(novo)

    # Valida e efetiva a troca do Pokémon ativo pelo Pokémon escolhido da equipe.
    def trocar_pokemon(self, novo: Pokemon):

        treinador = self.__turno_atual

        indice = 0
        for i in range(len(self.__participantes)):
            if self.__participantes[i] == treinador:
                indice = i
                break

        # Verifica e avisa que o pokémon não está na equipe do treinador.
        if novo not in treinador.pokemons:
            print("Este Pokémon não pertence à equipe!")
            return False

        # Verifica e avisa se o pokémon está disponivel.
        if novo.nocauteado or novo.hp <= 0:
            print("Este Pokémon está nocauteado!")
            return False

        # Verifica se o novo pokémon não é o mesmo que já está em campo.
        if novo == self.__pokemons_ativos[indice]:
            print("Este Pokémon já está ativo!")
            return False

        treinador.selecionar_pokemon(novo)

        self.__pokemons_ativos[indice] = novo

        print(f"\n{novo.nome} entrou na batalha!")

        return True

    # Solicita ao jogador ou escolhe aleatoriamente o próximo Pokémon disponível após um nocaute.
    def preparar_proximo_pokemon(self, treinador):

        disponiveis = []
        for p in treinador.pokemons:
            if p.hp > 0 and not p.nocauteado:
                disponiveis.append(p)

        if not disponiveis:
            self.verificar_vencedor()
            return

        print(f"\n{treinador.nome} precisa escolher outro Pokémon!")

        if treinador == self.__jogador:

            while True:

                for i, pokemon in enumerate(disponiveis):
                    print(f"{i + 1} - {pokemon.nome}")

                entrada = input("Escolha seu próximo Pokémon: ")

                if not entrada.isdigit():
                    print("Digite um número válido!")
                else:
                    escolha = int(entrada) - 1

                    if 0 <= escolha < len(disponiveis):
                        novo = disponiveis[escolha]
                        break

                    print("Escolha inválida!")

        else:
            novo = random.choice(disponiveis)

        treinador.selecionar_pokemon(novo)

        indice = 0
        for i in range(len(self.__participantes)):
            if self.__participantes[i] == treinador:
                indice = i
                break

        self.__pokemons_ativos[indice] = novo

        print(f"{novo.nome} entrou na batalha!")

    # Lista os itens disponíveis no inventário e permite escolher um item e, quando necessário, um alvo.
    def selecionar_item(self, treinador):

        inventario = []
        for item in treinador.inventario:
            if item.quantidade > 0:
                inventario.append(item)

        if not inventario:
            print("Seu inventário está vazio!")
            return False

        print("\n======= INVENTÁRIO =======")

        for i, item in enumerate(inventario):
            print(f"{i + 1} - {type(item).__name__} (Quantidade: {item.quantidade})")

        entrada = input("\nEscolha um item: ")

        if not entrada.isdigit():
            print("Digite um número válido!")
            return False

        escolha = int(entrada) - 1

        if escolha < 0 or escolha >= len(inventario):
            print("Item inválido!")
            return False

        item = inventario[escolha]

        habilidade = None
        alvo = None

        # O Reviver permite escolher um Pokémon nocauteado da equipe,
        # inclusive quando ele não é o Pokémon ativo.
        if isinstance(item, Reviver):
            nocauteados = [
                pokemon for pokemon in treinador.pokemons
                if pokemon.nocauteado or pokemon.hp <= 0
            ]

            if not nocauteados:
                print("Nenhum Pokémon da equipe está nocauteado.")
                return False

            print("\n===== ESCOLHA UM POKÉMON NOCAUTEADO =====")
            for i, pokemon in enumerate(nocauteados):
                print(f"{i + 1} - {pokemon.nome}")

            entrada_alvo = input("\nEscolha o Pokémon: ")

            if not entrada_alvo.isdigit():
                print("Digite um número válido!")
                return False

            escolha_alvo = int(entrada_alvo) - 1

            if escolha_alvo < 0 or escolha_alvo >= len(nocauteados):
                print("Pokémon inválido!")
                return False

            alvo = nocauteados[escolha_alvo]

        # Elixir precisa de uma habilidade como alvo.
        if isinstance(item, Elixir):

            pokemon = treinador.pokemon_atual

            for i, h in enumerate(pokemon.habilidades):
                print(f"{i + 1} - {h.nome} (PP: {h.pp_atual}/{h.pp_maximo})")

            entrada_habilidade = input("Escolha a habilidade: ")

            if not entrada_habilidade.isdigit():
                print("Digite um número válido!")
                return False

            escolha_habilidade = int(entrada_habilidade) - 1

            if escolha_habilidade < 0 or escolha_habilidade >= len(pokemon.habilidades):
                print("Habilidade inválida!")
                return False

            habilidade = pokemon.habilidades[escolha_habilidade]

        return self.usar_item(item, habilidade, alvo)

    # Confirma que o item pertence ao treinador atual e chama o metodo de usar_item.
    def usar_item(self, item: Item, habilidade: Habilidade = None, alvo: Pokemon = None):

        treinador = self.__turno_atual

        if item not in treinador.inventario:
            print("Este item não está no inventário!")
            return False

        return treinador.usar_item(item, habilidade, alvo)

    # Faz o adversário escolher automaticamente uma habilidade ou trocar de Pokémon.
    def turno_adversario(self):

        treinador = self.__adversario
        pokemon = treinador.pokemon_atual

        print(f"\nTurno de {treinador.nome}!")
        print(f"{pokemon.nome} está se preparando para atacar!")

        habilidades_disponiveis = []
        for h in pokemon.habilidades:
            if h.pp_atual >= h.pp_custo:
                habilidades_disponiveis.append(h)

        if habilidades_disponiveis:

            habilidade = random.choice(habilidades_disponiveis)

            print(f"\n{treinador.nome} escolheu {habilidade.nome}!")

            self.executar_ataque(habilidade)

        else:

            print(f"{pokemon.nome} não possui PP suficiente!")

            disponiveis = []
            for p in treinador.pokemons:
                if p != pokemon and p.hp > 0 and not p.nocauteado:
                    disponiveis.append(p)

            if disponiveis:

                novo = random.choice(disponiveis)

                print(f"{treinador.nome} decidiu trocar de Pokémon!")

                self.trocar_pokemon(novo)

            else:
                print("O adversário não possui ações disponíveis!")

    # Exibe o encerramento da batalha, o vencedor e o total de turnos realizados.
    def finalizar_batalha(self):

        print("\n================================")
        print("        FIM DA BATALHA!")
        print("================================")

        if self.__vencedor is not None:

            print(f"Vencedor: {self.__vencedor.nome}")

        print(f"Total de turnos: {self.__turnos}")

        print("================================")
