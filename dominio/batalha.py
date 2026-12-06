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

    def iniciar_batalha(self):
        pass

    def conceder_insignia(self):
        self.__desafiante.insignias += 1

    def verificar_vitoria(bool):
        pass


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
