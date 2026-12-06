from abc import ABC, abstractmethod
from pokemon import *


class Item(ABC):
    def __init__(self, nome: str, quantidade: int):
        self.__nome = nome
        self.__quantidade = quantidade

    @abstractmethod
    def usar(self, alvo: Pokemon):
        pass


class Treinador(Item):
    def __init__(
        self,
        nome: str,
        insignias: int,
        inventario: list[Item],
        pokemons: list[Pokemon],
        pokemon_atual: Pokemon,
    ):
        self.__nome = nome
        self.__insignias = insignias
        self.__inventario = inventario
        self.__pokemons = pokemons
        self.__pokemon_atual = pokemon_atual

    def get_pokemons(self):
        return self.__pokemons

    def adicionar_pokemon(self, p: Pokemon):
        pass

    def remover_pokemon(self, p: Pokemon):
        pass

    def selecionar_pokemon(self, p: Pokemon):
        pass

    def usar_item(item: Item):
        pass
