from dominio.pokemon import Pokemon

class Habilidade():
    def __init__(self, nome:str, tipo:str, categoria:str, poder:int, precisao:float, usos_maximos:int):
        self.__nome = nome
        self.__tipo = tipo              # normal, planta, eletrico, fogo, terra etc

        # ATENÇÃO: A categoria abaixo não estava no UML, mas é necessária para o código
        self.__categoria = categoria    # dano, cura, buff, debuff

        self.__poder = poder
        self.__precisao = precisao
        self.__usos_maximos = usos_maximos
        self.__usos_restantes = usos_maximos

    def executar(self, alvo:Pokemon):
        # Logica para executar uma habilidade
        pass

    def restaurar_usos(item):
        # Logica para restaurar uso de habilidade com item
        pass

    @property
    def tipo(self):
        return self.__tipo

    @property.setter
    def tipo(self, tipo):
        self.__tipo = tipo

# ===== HABILIDADES DO TIPO NORMAL =====
arranhao = Habilidade("Arranhão", "normal", "dano", 999, 95, 20)
soco_forte = Habilidade("Soco Forte", "normal", "dano", 999, 100, 30)

# ===== HABILIDADES DO TIPO ELETRICO =====
choque_do_trovao = Habilidade("Choque do Trovão", "eletrico", "dano", 999, 90, 20)

# ===== HABILIDADES DO TIPO FOGO =====
brasa = Habilidade("Brasa", "fogo", "dano", 40, 100, 30)
presa_de_fogo = Habilidade("Presa de Fogo", "fogo", "dano", 65, 100, 20)