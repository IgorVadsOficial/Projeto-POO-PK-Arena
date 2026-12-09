from abc import ABC, abstractmethod
from habilidades import Habilidade

# Inteface atacavel
class Atacavel(ABC):
    @abstractmethod
    def receber_dano(self, dano:int):
        pass

    @abstractmethod
    def esta_vivo(self):
        pass

class Pokemon(Atacavel):
    def __init__(self, nome:str, tipo, hp_maximo:int, ataque:int, defesa:int, ataque_especial:int, defesa_especial:int, velocidade:int, habilidades:list[Habilidade]):
        self.__nome = nome
        self.__tipo = tipo
        self.__hp_maximo = hp_maximo
        self.__hp = hp_maximo   # <---- HP atual, começa do mesmo tamanho que hp máximo
        self.__nocauteado = False
        self.__ataque = ataque
        self.__defesa = defesa
        self.__ataque_especial = ataque_especial    # ATENÇÃO: Não estava na UML
        self.__defesa_especial = defesa_especial    # ATENÇÃO: Não estava na UML
        self.__velocidade = velocidade
        self.__habilidades = []

        # ATENÇÃO: ESSA VERIFICAÇÃO TEM QUE MUDAR DEPOIS
        # SUGESTÃO: Se o for declaro mais que 4 habilidades
        # deve-se considerar apenas as 4 primeiras e ignorar o resto;
        if len(habilidades) > 4:
            print("Um Pokémon pode ter no máximo 4 habilidades.")
        else:
            self.__habilidades = habilidades

    def atacar(self, habilidade, alvo):
        habilidade.executar(self, alvo)

    def receber_dano(self, dano:int):
        self.hp = self.hp - dano

        if self.hp < 0:     # Se o HP for menor que zero, o Pokmeon é nocauteado
            self.hp = 0
            self.nocauteado = True

    def curar(self, quantidade:int):
        # Lógica para curar o pokemon e atualizar o HP atual
        pass

    @property
    def nome(self):
        return self.__nome

    @property.setter
    def nome(self, nome):
        self.__nome = nome

    @property
    def tipo(self):
        return self.__tipo

    @property.setter
    def tipo(self, tipo):
        self.__tipo = tipo

    @property
    def hp_maximo(self):
        return self.__hp_maximo

    @property.setter
    def hp_maximo(self, valor_hp_maixmo):
        self.__hp_maximo = valor_hp_maixmo

    @property
    def hp(self):
        return self.__hp

    @property.setter
    def hp(self, valor_hp):
        if valor_hp >= self.__hp_maximo:                    # Caso valor seja maior que HP maximo
            self.__hp = self.__hp_maximo
        elif valor_hp > 0 and valor_hp < self.__hp_maximo:  # Caso valor seja maior que zero e menor que hp máximo
            self.__hp = valor_hp
        else:                           # Caso valor seja menor que zero (não deve existir vida negativa)
            self.__hp = 0

    @property
    def nocauteado(self):
        return self.__nocauteado

    @property.setter
    def nocauteado(self, nocaute:bool):
        self.__nocauteado = nocaute
    

    @property
    def ataque(self):
        return self.__ataque

    @property.setter
    def ataque(self, valor_ataque):
        self.__ataque = valor_ataque

    @property
    def defesa(self):
        return self.__defesa

    @property.setter
    def defesa(self, valor_defesa):
        self.__defesa = valor_defesa

    @property
    def ataque_especial(self):
        return self.__ataque_especial

    @property.setter
    def ataque_especial(self, valor_ataque_especial):
        self.__ataque_especial = valor_ataque_especial

    @property
    def defesa_especial(self):
        return self.__defesa_especial

    @property.setter
    def defesa_especial(self, valor_defesa_especial):
        self.__defesa_especial = valor_defesa_especial

    @property
    def habilidades(self):
        #logica para pegar as informações da atividade
        pass

    @property.setter
    def habilidades(self, nome_habilidade:Habilidade):
        #logica para adicionar uma nova habilidade ao pokemon
        pass