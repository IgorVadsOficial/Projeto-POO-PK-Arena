
class Habilidade():
    def __init__(self, nome:str, tipo:str, categoria:str, poder:int, precisao:float, usos_maximos:int):
        self.__nome = nome
        self.__tipo = tipo              # normal, planta, eletrico, fogo, terra etc

        # ATENÇÃO: A categoria abaixo não estava no UML, mas é necessária para o código
        self.__categoria = categoria    # dano, cura, buff, debuff

        self.__poder = poder
        self.__precisao = precisao          # ATENÇÃO, LEMBRAR DE LEVAR ISSO EM CONSIDERAÇÃO NO CALCULO DE ACERTO
        self.__pp_maximo = usos_maximos
        self.__pp_atual = usos_maximos
        self.__pp_custo = 1

    def executar(self, quem_executou, alvo):
        # Logica para executar uma habilidade
        if self.pp_custo <= self.pp_atual:      # <--------- Checagem se o pokemon tem PP para executar o movimento
            self.pp_atual = self.pp_atual - self.pp_custo   # Gastando o PP
            if self.categoria == "ataque" or self.categoria == "ataque especial":
                dano_fase_01 = ((2 * 10)/5) + 2
                dano_fase_02 = dano_fase_01 * self.poder

                if self.categoria == "ataque":
                    dano_fase_03 = dano_fase_02 * quem_executou.ataque / alvo.defesa
                else:
                    dano_fase_03 = dano_fase_02 * quem_executou.ataque_especial / alvo.defesa_especial

                dano_fase_04 = (dano_fase_03 / 50) + 2

                # Calculando STAB
                if self.tipo == quem_executou.tipo:
                    dano_final = int(dano_fase_04 * 1.5)
                else:
                    dano_final = int(dano_fase_04)

                alvo.receber_dano(dano_final)
        else:
            print("PP insuficiente")    # PLACEHOLDER, MUDAR ASSIM QUE POSSÍVEL

    def restaurar_usos(item):
        # Logica para restaurar uso de habilidade com item
        pass

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, novo_nome):
        self.__nome = novo_nome
    
    @property
    def tipo(self):
        return self.__tipo

    @tipo.setter
    def tipo(self, tipo):
        self.__tipo = tipo

    @property
    def categoria(self):
        return self.__categoria

    @categoria.setter
    def categoria(self, valor_categoria):
        self.__categoria = valor_categoria

    @property
    def poder(self):
        return self.__poder

    @poder.setter
    def poder(self, valor_poder):
        self.__poder = valor_poder

    @property
    def pp_maximo(self):
        return self.__pp_maximo

    @pp_maximo.setter
    def pp_maximo(self, valor_pp_maximo):
        self.__pp_maximo = valor_pp_maximo

    @property
    def pp_atual(self):
        return self.__pp_atual

    @pp_atual.setter
    def pp_atual(self, valor_pp_atual):
        self.__pp_atual = valor_pp_atual

    @property
    def pp_custo(self):
        return self.__pp_custo

    @pp_custo.setter
    def pp_custo(self, valor_pp_custo):
        self.__pp_custo == valor_pp_custo


# Preenchendo habilidades: NOME --> TIPO --> CAREGORIA --> PODER --> PRECISAO --> PP
# ===== HABILIDADES DO TIPO NORMAL =====
arranhao = Habilidade("Arranhão", "normal", "ataque", 40, 100, 35)
pancada = Habilidade("Pancada", "normal", "ataque", 40, 100, 35)
pancada_brusca = Habilidade("Pancada Brusca", "normal", "ataque", 80, 75, 20)

# ===== HABILIDADES DO TIPO ELETRICO =====
choque_do_trovao = Habilidade("Choque do Trovão", "eletrico", "ataque especial", 40, 100, 30)   # Tem efeito secundário de 10% de causar paralisia

# ===== HABILIDADES DO TIPO FOGO =====
brasa = Habilidade("Brasa", "fogo", "dano", 40, 100, 30)
presa_de_fogo = Habilidade("Presa de Fogo", "fogo", "ataque especial", 65, 100, 20)