from abc import ABC, abstractmethod
from dominio.habilidades import Habilidade

# Inteface atacavel
class Atacavel(ABC):
    @abstractmethod
    def receber_dano(self, dano:int):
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

        # ATENÇÃO: ESSA VERIFICAÇÃO TEM QUE MUDAR DEPOIS
        # SUGESTÃO: Se o for declaro mais que 4 habilidades
        # deve-se considerar apenas as 4 primeiras e ignorar o resto;
        if len(habilidades) > 4:
            print("Um Pokémon pode ter no máximo 4 habilidades.")
        else:
            self.__habilidades = habilidades

    def atacar(self, alvo):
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

    @property
    def ataque(self):
        return self.__ataque

    @property.setter
    def ataque(self, valor_ataque):
        self.__ataque = valor_ataque

    @property
    def hp_atual(self):
        return self.__hp_atual

    @property.setter
    def hp_atual(self, valor_hp):
        if valor_hp >= self.__hp_maximo:                    # Caso valor seja maior que HP maximo
            self.__hp_atual = self.__hp_maximo
        elif valor_hp > 0 and valor_hp < self.__hp_maximo:  # Caso valor seja maior que zero e menor que hp máximo
            self.__hp_atual = valor_hp
        else:                           # Caso valor seja menor que zero (não deve existir vida negativa)
            self.__hp_atual = 0

    @property.setter
    def habilidades(self, nome_habilidade):
        #logica para adicionar uma nova habilidade ao pokemon
        pass