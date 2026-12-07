from abc import ABC, abstractmethod
from pokemon import *


class Item(ABC):
    def __init__(self, nome: str, quantidade: int):
        self.__nome = nome
        self.__quantidade = quantidade

    @property
    def quantidade(self) -> int:
        return self.__quantidade

    # max(0, valor) impede que a quantidade de itens fique negativa.
    @quantidade.setter
    def quantidade(self, valor: int):
        self.__quantidade = max(0, valor)

    # Metodo abstrato para ser instanciado dentro da classe filha de Item.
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
    def nome(self):
        return self.__nome

    @property
    def pokemon_atual(self):
        return self.__pokemon_atual

    @property
    def inventario(self):
        return self.__inventario

    @property
    def pokemons(self):
        return self.__pokemons

    @property
    def insignias(self):
        return self.__insignias

    @insignias.setter
    def insignias(self, valor: int):
        self.__insignias = valor

    # Se o treinador não tiver com o pokémon, o pókemon que ele selecionou é adicionado á lista de pokémons.
    def adicionar_pokemon(self, p: Pokemon):
        if p not in self.__pokemons:
            self.__pokemons.append(p)

    # Se o treinador tiver com o pokémon, o pókemon que ele selecionou é removido da lista de pokémons.
    def remover_pokemon(self, p: Pokemon):
        if p in self.__pokemons:
            self.__pokemons.remove(p)
        else:
            print("Você não pode remover esse Pokémon porque você não está com ele!")

    # Se o treinador tiver com o pokémon o pókemon que ele selecionou vira o atual.
    def selecionar_pokemon(self, p: Pokemon):
        if p in self.__pokemons:
            self.__pokemon_atual = p

    def usar_item(self, item: Item):
        # Se o item não tiver no inventario é avisado.
        if item not in self.__inventario:
            print("Este item não está no inventário.")

        # Verifica e avisa se o item tiver acabau.
        if item.quantidade <= 0:
            print("Este item acabou.")

        # Verifica e avisa se o Treinador não tiver nenhum pokémon equipado no momento.
        if self.__pokemon_atual is None:
            print("Nenhum Pokémon não está selecionado.")

        # Usa o item.
        item.usar(self.__pokemon_atual)

        # Se o item tiver acabado ele é removido do inventário.
        if item.quantidade == 0:
            self.__inventario.remove(item)
