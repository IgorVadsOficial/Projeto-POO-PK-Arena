from abc import ABC, abstractmethod
from dominio.habilidades import Habilidade

# Inteface atacavel
class Atacavel(ABC):
    @abstractmethod
    def receber_dano(self, dano:int):
        # Lógica para receber dano e atualizar o HP atual
        pass

    @abstractmethod
    def esta_vivo(self):
        pass

class Pokemon(Atacavel):
    def __init__(self, nome:str, tipo, hp_maximo:int, ataque:int, defesa:int, velocidade:int, habilidades:list[Habilidade]):
        self.__nome = nome
        self.__tipo = tipo
        self.__hp_maximo = hp_maximo
        self.__hp_atual = hp_maximo
        self.__ataque = ataque
        self.__defesa = defesa
        self.__velocidade = velocidade
        self.__habilidades = habilidades

    def atacar(self, outro_pokemon:Pokemon):
        # Lógica de ataque entre pokemons
        pass

    def receber_dano(self, dano:int):
        # Lógica para receber dano e atualizar o HP atual
        pass

    def curar(self, quantidade:int):
        # Lógica para curar o pokemon e atualizar o HP atual
        pass

    def esta_vivo(self):
        if self.__hp_atual > 0:
            return True
        else:
            return False

    def set_habilidades(self, nome_habilidade):
        #logica para adicionar uma nova habilidade ao pokemon
        pass