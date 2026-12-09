from treinador import *
from pokemon import *
from habilidades import *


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

    def iniciar_batalha(self) -> Batalha:
        pass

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
    def __init__(
        self,
        turnos: int,
        participantes: list[Treinador],
        pokemon_ativos: list[Pokemon],
        turno_atual: Treinador,
        finaliza: bool,
    ):
        self.__turnos = turnos
        self.__participantes = participantes
        self.__pokemon_ativos = pokemon_ativos
        self.__turno_atual = turno_atual
        self.__finalizada = finaliza

    def iniciar_batalha(self):
        pass

    def finalizar_batalha(self):
        pass

    def trocar_pokemon(novo: Pokemon):
        pass

    def executar_ataque(h: Habilidade):
        pass

    def usar_item(item: Item):
        pass

    def verificar_vencedor():
        pass
