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

    @property
    def pokemons(self):
        return self.__pokemons

    @property
    def insignias(self):
        return self.__insignias

    @insignias.setter
    def insignias(self, valor: int):
        self.__insignias = valor

    def adicionar_pokemon(self, p: Pokemon):
        if p not in self.__pokemons:
            self.__pokemons.append(p)

    def remover_pokemon(self, p: Pokemon):
        if p in self.__pokemons:
            self.__pokemons.remove(p)
        else:
            print("Você não pode remover esse Pokémon porque você não está com ele!")

    def selecionar_pokemon(self, p: Pokemon):
        if p in self.__pokemons:
            self.__pokemon_atual = p

    def usar_item(item: Item):
        pass
