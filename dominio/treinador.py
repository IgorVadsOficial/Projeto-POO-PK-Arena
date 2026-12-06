from abc import ABC, abstractmethod
from pokemon import *

class Treinador:
    def __init__(self,nome:str,insignias:int,inventario:list,pokemons:list,pokemon_atual:str):
        self.__nome = nome
        self.__insignias = insignias
        self.__inventario = inventario
        self.__pokemons = pokemons
        self.__pokemon_atual = pokemon_atual
        
class Item(ABC):
    def __init__(self,nome:str,quantidade:int):
        self.__nome = nome
        self.__quantidade = quantidade
        
    @abstractmethod
    def usar(self,alvo):
        pass