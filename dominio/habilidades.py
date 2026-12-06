# from dominio.pokemon import Pokemon

class Habilidade():
    def __init__(self, nome:str, tipo, poder:int, precisao:float, usos_maximos:int):
        self._nome = nome
        self._tipo = tipo
        self._poder = poder
        self._precisao = precisao
        self._usos_maximos = usos_maximos
        self._usos_restantes = usos_maximos

    def executar(self, alvo):
        # Logica para executar uma habilidade
        pass

    def restaurar_usos(item):
        # Logica para restaurar uso de habilidade com item
        pass