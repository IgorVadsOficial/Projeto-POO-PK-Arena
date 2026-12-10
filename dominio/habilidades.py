
class Habilidade():
    def __init__(self, nome:str, tipo:str, categoria:str, poder:float, precisao:float, usos_maximos:int):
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
        if self.pp_atual >= self.pp_custo:      # <--------- Checagem se o pokemon tem PP para executar o movimento
            self.pp_atual = self.pp_atual - self.pp_custo   # Gastando o PP

            if self.categoria == "ataque" or self.categoria == "ataque especial":
                self.calcular_dano(quem_executou, alvo)

            elif self.categoria == "cura":
                self.calcular_cura(alvo)

        else:
            print("PP insuficiente")    # PLACEHOLDER, MUDAR ASSIM QUE POSSÍVEL

    def calcular_dano(self, quem_atacou, alvo):
        dano_fase_01 = ((2 * 10)/5) + 2
        dano_fase_02 = dano_fase_01 * self.poder

        if self.categoria == "ataque":
            dano_fase_03 = dano_fase_02 * quem_atacou.ataque / alvo.defesa
        else:
            dano_fase_03 = dano_fase_02 * quem_atacou.ataque_especial / alvo.defesa_especial

        dano_fase_04 = (dano_fase_03 / 50) + 2

        # Calculando STAB
        if self.tipo in quem_atacou.tipos:
            dano_final = int(dano_fase_04 * 1.5)
        else:
            dano_final = int(dano_fase_04)

        alvo.receber_dano(dano_final)

    def calcular_cura(self, alvo):
        alvo.hp = int(min(alvo.hp + (alvo.hp_maximo * self.poder), alvo.hp_maximo))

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
        self.__pp_custo = valor_pp_custo


# Preenchendo habilidades: NOME --> TIPO --> CAREGORIA --> PODER --> PRECISAO --> PP
# ===== HABILIDADES DO TIPO NORMAL =====
arranhao = Habilidade("Arranhão", "normal", "ataque", 40, 100, 35)
pancada = Habilidade("Pancada", "normal", "ataque", 40, 100, 35)
pancada_brusca = Habilidade("Pancada Brusca", "normal", "ataque", 80, 75, 20)
recuperacao = Habilidade("Recuperação", "normal", "cura", 0.5, 0, 10)
investida = Habilidade("Investida", "normal", "ataque", 40, 100, 35)
cabecada = Habilidade("Cabeçada", "normal", "ataque", 70, 100, 15)
corte = Habilidade("Corte", "normal", "ataque", 70, 100, 20)
ataque_rapido = Habilidade("Ataque Rápido", "normal", "ataque", 40, 100, 30)

# ===== HABILIDADES DO TIPO ELETRICO =====
choque_do_trovao = Habilidade("Choque do Trovão", "eletrico", "ataque especial", 40, 100, 30)   # Tem efeito secundário de 10% de causar paralisia
raio = Habilidade("Raio", "eletrico", "ataque especial", 90, 100, 15)
trovao = Habilidade("Trovão", "eletrico", "ataque especial", 110, 70, 10)
esfera_eletrica = Habilidade("Esfera Elétrica", "eletrico", "ataque especial", 80, 100, 10)

# ===== HABILIDADES DO TIPO FOGO =====
brasa = Habilidade("Brasa", "fogo", "ataque especial", 40, 100, 30)
presa_de_fogo = Habilidade("Presa de Fogo", "fogo", "ataque especial", 65, 100, 20)
lanca_chamas = Habilidade("Lança-Chamas", "fogo", "ataque especial", 90, 100, 15)
giro_de_fogo = Habilidade("Giro de Fogo", "fogo", "ataque especial", 35, 85, 15)
explosao_de_fogo = Habilidade("Explosão de Fogo", "fogo", "ataque especial", 110, 85, 5)

# ===== HABILIDADES DO TIPO ÁGUA =====
jato_de_agua = Habilidade("Jato d'Água", "agua", "ataque especial", 40, 100, 25)
pistola_de_agua = Habilidade("Pistola d'Água", "agua", "ataque especial", 40, 100, 25)
hidro_bomba = Habilidade("Hidro Bomba", "agua", "ataque especial", 110, 80, 5)
cauda_dagua = Habilidade("Cauda d'Água", "agua", "ataque", 90, 90, 10)

# ===== HABILIDADES DO TIPO SOMBRIO =====
mordida = Habilidade("Mordida", "sombrio", "ataque", 60, 100, 25)

# ===== HABILIDADES DO TIPO GRAMA =====
chicote_de_vinha = Habilidade("Chicote de Vinha", "grama", "ataque", 45, 100, 25)
folha_navalha = Habilidade("Folha Navalha", "grama", "ataque", 55, 95, 25)
raio_solar = Habilidade("Raio Solar", "grama", "ataque especial", 120, 100, 10)
bomba_de_sementes = Habilidade("Bomba de Sementes", "grama", "ataque", 80, 100, 15)

# ===== HABILIDADES DO TIPO VENENO =====
bomba_de_lodo = Habilidade("Bomba de Lodo", "veneno", "ataque especial", 90, 100, 10)
acido = Habilidade("Ácido", "veneno", "ataque especial", 40, 100, 30)

# ===== HABILIDADES DO TIPO PEDRA =====
lancamento_de_pedras = Habilidade("Lançamento de Pedras", "pedra", "ataque", 50, 90, 15)
deslizamento_de_pedras = Habilidade("Deslizamento de Pedras", "pedra", "ataque", 75, 90, 10)

# ===== HABILIDADES DO TIPO TERRESTRE =====
terremoto = Habilidade("Terremoto", "terrestre", "ataque", 100, 100, 10)
magnitude = Habilidade("Magnitude", "terrestre", "ataque", 70, 100, 30)

# ===== HABILIDADES DO TIPO LUTADOR =====
soco_dinamico = Habilidade("Soco Dinâmico", "lutador", "ataque", 100, 50, 5)

# ===== HABILIDADES DO TIPO AÇO =====
garra_de_metal = Habilidade("Garra de Metal", "aco", "ataque", 50, 95, 35)
cauda_de_ferro = Habilidade("Cauda de Ferro", "aco", "ataque", 100, 75, 15)
