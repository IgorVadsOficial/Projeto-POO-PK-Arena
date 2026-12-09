from treinador import *
from pokemon import *
from habilidades import *
from itens import *

class Ginasio:
    def __init__(
        self, nome: str, lider: Treinador, desafiante: Treinador, insignia: str
    ):
        self.__nome = nome
        self.__lider = lider
        self.__desafiante = desafiante
        self.__insignia = insignia

    @property
    def nome(self):
        return self.__nome

    @property
    def lider(self):
        return self.__lider

    @property
    def desafiante(self):
        return self.__desafiante

    @property
    def insignia(self):
        return self.__insignia

    def iniciar_batalha(self):
        pass

    # Metodo que dá a insignia para o treinador desafiante quando ele vence o lider.
    def conceder_insignia(self):
        # Verifica e avisa se não tem um desafiante no ginasio.
        if self.desafiante is None:
            print("Não há desafiante para receber a insignia.")
            return False
        # Concede a medalha para o desafiante e mostra que e qual insignia recebeu.
        self.desafiante.insignias += 1
        print(f"{self.desafiante.nome} recebeu a {self.insignia}!")
        return True

    # ATENÇÃO: Não adicionei o metodo "verificar_vitoria" que está na UML porque vitória deveria ser determinada por Batalha, enquanto Ginasio apenas deveria iniciar batalha e conceder a recompensa.


class Batalha:
    def __init__(self,turnos: int, participantes: list[Treinador], pokemons_ativos: list[Pokemon],
atacante_atual: Treinador,finalizada: bool,):

        # Verifica e avisa se tem a quantidade certa de treinadores.
        if len(participantes) != 2:
            raise ValueError("Deve ter exatamente dois treinadores.")

        # Verifica e avisa se tem a quantidade certa de pokemons ativos.
        if len(pokemons_ativos) != 2:
            raise ValueError("Deve haver um Pokémon ativo para cada treinador.")

        # Verifica e avisa se o treinador está na batalha atual.
        if atacante_atual not in participantes:
            raise ValueError("O treinador do turno atual deve participar da batalha.")

        # Verifica se cada Pokémon ativo pertence à equipe do treinador correspondente.
        for i, treinador in enumerate(participantes):
            pokemon = pokemons_ativos[i]
            if pokemon not in treinador.pokemons:
                raise ValueError("O Pokémon ativo não pertence à equipe do treinador.")
            # Verifica se o Pokémon ativo está nocauteado.
            if pokemon.nocauteado:
                raise ValueError(f"O Pokémon ativo de {treinador.nome} está nocauteado.")

        self.__turnos = turnos
        self.__participantes = participantes
        self.__pokemons_ativos = pokemons_ativos
        self.__turno_atual = atacante_atual
        self.__finalizada = finalizada
        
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

    def iniciar_batalha(self):
        pass

    def finalizar_batalha(self):
        pass

    def trocar_pokemon(self, novo: Pokemon):
        pass

    def executar_ataque(self, h: Habilidade):
        pass

    def usar_item(self, item: Item, habilidade: Habilidade = None):
        # Verifica se o item está no inventário do treinador atual.
        if item not in self.__turno_atual.inventario:
            print("Este item não está no inventário do treinador atual.")
            return False
        else:
            return self.__turno_atual.usar_item(item, habilidade)

    def verificar_vencedor(self):
        pass
