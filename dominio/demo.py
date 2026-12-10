from pokemon import *
from habilidades import *
from treinador import *
from batalha import *
from itens import *

arranhao_A = Habilidade("Arranhão", "normal", "ataque", 40, 100, 35)

arranhao_B = Habilidade("Arranhão", "normal", "ataque", 40, 100, 35)

pikachu = Pokemon(
    nome="Pikachu",
    tipos=["eletrico"],
    hp_maximo=35,
    ataque=55,
    defesa=30,
    ataque_especial=50,
    defesa_especial=40,
    velocidade=90,
    habilidades=[arranhao_A, choque_do_trovao, cauda_de_ferro, raio],
)

geodude = Pokemon(
    nome="Geodude",
    tipos=["pedra", "terrestre"],
    hp_maximo=40,
    ataque=80,
    defesa=100,
    ataque_especial=30,
    defesa_especial=30,
    velocidade=20,
    habilidades=[arranhao_B, pancada_brusca, investida],
)

bulbassauro = Pokemon(
    nome="Bulbassauro",
    tipos=["planta", "veneno"],
    hp_maximo=45,
    ataque=49,
    defesa=49,
    ataque_especial=65,
    defesa_especial=65,
    velocidade=45,
    habilidades=[investida, chicote_de_vinha, acido, folha_navalha],
)

squirtle = Pokemon(
    nome="Squirtle",
    tipos=["agua"],
    hp_maximo=44,
    ataque=48,
    defesa=65,
    ataque_especial=50,
    defesa_especial=64,
    velocidade=43,
    habilidades=[investida, jato_de_agua, mordida, hidro_bomba],
)

ash = Treinador(
    nome="Ash",
    inventario=[
        PocaoDeCura(quantidade=2),
        Reviver(quantidade=1),
    ],
    pokemons=[pikachu, bulbassauro],
    pokemon_atual=pikachu,
)

brock = Treinador(
    nome="Brock",
    inventario=[],
    pokemons=[geodude, squirtle],
    pokemon_atual=geodude,
)

batalha = Batalha(
    turnos=1,
    participantes=[ash, brock],
    pokemons_ativos=[pikachu, geodude],
    atacante_atual=ash,
    finalizada=False,
)

print("============= DEMO DE BATALHA =============")
batalha.iniciar_batalha()
