from treinador import *

class Ginasio(Treinador):
    def __init__(self,nome:str,lider:Treinador,desafiante:Treinador,insignia:str):
        self.__nome = nome
        self.__lider = lider
        self.__desafiante = desafiante
        self.__insignia = insignia
        
    def iniciar_batalha(self):
        pass
    
    def conceder_insignia(self):
        pass
    
    def verificar_vitoria(bool):
        pass

class Batalha(Treinador): 
    def __init__(self,turnos:int,participantes:list,pokemon_ativos:list,turno_atual:Treinador,finaliza:bool):
        self.__turnos = turnos
        self.__participantes = participantes
        self.__pokemon_ativos = pokemon_ativos
        self.__turno_atual = turno_atual
        self.__finalizada = finaliza
        
    def iniciar_batalha(self):
        pass
    
    def finalizar_batalha(self):
        pass
    
    def trocar_pokemon(novo):
        pass
    
    def executar_ataque(h):
        pass
    
    def usar_item(item):
        pass
    
    def verificar_vencedor():
        pass