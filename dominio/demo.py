from pokemon import Pokemon
from habilidades import *
from treinador import Treinador
from batalha import Batalha, Ginasio

pikachu = Pokemon(
    nome="Pikachu",
    tipo="eletrico",
    hp_maximo=35,
    ataque=55,
    defesa=30,
    velocidade=90,
    habilidades=[arranhao, choque_do_trovao],
)

geodude = Pokemon(
    nome="Geodude",
    tipo="pedra",
    hp_maximo=40,
    ataque=80,
    defesa=100,
    velocidade=20,
    habilidades=[arranhao, soco_forte],
)

lider = Treinador(
    nome="Brock",
    insignias=1,
    inventario=[],
    pokemons=[geodude],
    pokemon_atual=geodude,
)

desafiante = Treinador(
    nome="Ash",
    insignias=0,
    inventario=[],
    pokemons=[pikachu],
    pokemon_atual=pikachu,
)

ginasio = Ginasio(
    nome="Ginásio de Pewter em Kanto",
    lider=lider,
    desafiante=desafiante,
    insignia="Insignia da Rocha",
)

batalha = Batalha(
    turnos=0,
    participantes=[lider, desafiante],
    pokemon_ativos=[geodude, pikachu],
    turno_atual=desafiante,
    finaliza=False,
)
