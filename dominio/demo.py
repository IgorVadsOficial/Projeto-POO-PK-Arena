from pokemon import *
from habilidades import *
from treinador import *
from batalha import *
from itens import *
from rich import print

pikachu = Pokemon(
    nome="Pikachu",
    tipos=["eletrico"],
    hp_maximo=35,
    ataque=55,
    defesa=30,
    ataque_especial=50,
    defesa_especial=40,
    velocidade=90,
    habilidades=[arranhao, choque_do_trovao],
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
    habilidades=[arranhao, pancada_brusca],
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
    habilidades=[investida, chicote_de_vinha, acido, folha_navalha]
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
    habilidades=[investida, jato_de_agua, mordida, hidro_bomba]
)

charmander = Pokemon(
    nome="Charmander",
    tipos=["fogo"],
    hp_maximo=39,
    ataque=52,
    defesa=43,
    ataque_especial=60,
    defesa_especial=50,
    velocidade=65,
    habilidades=[]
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
    pokemons_ativos=[geodude, pikachu],
    atacante_atual=desafiante,
    finalizada=False,
)

rodando = True

while rodando:
    print(f"============== [bold black]DEMO:[/bold black] [bold red]ARENA POKÉMON[/bold red] 👾 ==============")
    print("O que deseja testar na demo?")
    print("[1] - Iniciar Jogo\n[2] - Teste de habilidades\n[3] - Teste de Items\n[0] - Sair do jogo")
    opcao = int(input("Digite o número correspondente: ").strip())
    while opcao != 1 and opcao != 2 and opcao != 3 and opcao != 0:
        opcao = int(input("Opção inválida, digite 1, 2, 3 ou 0: "))
    match opcao:
        case 0:
            rodando = False
        # INICIANDO O JOGO
        case 1:
            print("============== [bold red]ARENA POKÉMON[/bold red] 👾 ==============")
            print(f"Boas vindas ao {ginasio.nome}!")
            print(f"Que bom vê-lo aqui. Como você se chama?")
            desafiante.nome = input("Nome de Treinador: ").strip() # <--- strip para remover espaços nas pontas
            print(f"É um prazer conhecê-lo, {desafiante.nome}!!")
            print(f"Quais Pokémons você quer registrar para competir no ginasio?")
            print(f"Escolha o primeiro:\n[1] {pikachu.nome} ⚡\n[2] {squirtle.nome}\n[3] {charmander.nome}")
            escolha = input("Digite o número correspondente: ")
            if escolha == 1:
                desafiante.pokemons[0] = pikachu_A = Pokemon(
                    nome="Pikachu",
                    tipos="eletrico",
                    hp_maximo=35,
                    ataque=55,
                    defesa=30,
                    ataque_especial=50,
                    defesa_especial=40,
                    velocidade=90,
                    habilidades=[arranhao, choque_do_trovao],
                )
            elif escolha == 2:
                desafiante.pokemons[0] = squirtle_A = Pokemon(
                    nome="Squirtle",
                    tipos="agua",
                    hp_maximo=44,
                    ataque=48,
                    defesa=65,
                    ataque_especial=50,
                    defesa_especial=64,
                    velocidade=43,
                    habilidades=[arranhao]
                )
            elif escolha == 3:
                desafiante.pokemons[0] = charmander_A = Pokemon(
                    nome="Charmander",
                    tipos="fogo",
                    hp_maximo=39,
                    ataque=52,
                    defesa=43,
                    ataque_especial=60,
                    defesa_especial=50,
                    velocidade=65,
                    habilidades=[arranhao]
                )
            print(f"Certo, {desafiante.nome}!! Você irá batalhar contra {lider.nome}!")
            print(f"{lider.nome} tem {lider.pokemons[0].nome} como primeiro Pokémon para você treinar em uma batalha de verdade.")

        # TESTANDO GOLPES E CALCULO DE DANO
        case 2:
            print(f"===== {desafiante.nome} =====")
            print(f"Pokemon atual: {desafiante.pokemon_atual.nome}")
            print(f"HP atual: {desafiante.pokemon_atual.hp}/{desafiante.pokemon_atual.hp_maximo}\nAtaque: {desafiante.pokemon_atual.ataque}\nDefesa: {desafiante.pokemon_atual.defesa}")
            print(f"===== {lider.nome} =====")
            print(f"Pokemon atual: {lider.pokemon_atual.nome}")
            print(f"HP atual: {lider.pokemon_atual.hp}/{lider.pokemon_atual.hp_maximo}\nAtaque: {lider.pokemon_atual.ataque}\nDefesa: {lider.pokemon_atual.defesa}")
            print(f"============ Turno do {desafiante.nome}!! ============")
            print(f"Sua vez!!\nEscolha uma habilidade:\n[1] - {desafiante.pokemon_atual.habilidades[0].nome}\n[2] - {desafiante.pokemon_atual.habilidades[1].nome}")
            escolha = int(input(f"Digite a habilidade que o {desafiante.pokemon_atual.nome} vai lançar em {lider.pokemon_atual.nome}!!").strip())
            if escolha == 1:
                desafiante.pokemon_atual.habilidades[0].executar(
                    desafiante.pokemon_atual,
                    lider.pokemon_atual
                    )
                print(f"Wow!! {desafiante.pokemon_atual.nome} lançou {desafiante.pokemon_atual.habilidades[0].nome} e causou {lider.pokemon_atual.hp_maximo - lider.pokemon_atual.hp} de dano no {lider.pokemon_atual.nome}")
            else:
                desafiante.pokemon_atual.habilidades[0].executar(
                    desafiante.pokemon_atual,
                    lider.pokemon_atual
                    )
                print(f"Wow!! {desafiante.pokemon_atual.nome} lançou {desafiante.pokemon_atual.habilidades[1].nome} e causou {lider.pokemon_atual.hp_maximo - lider.pokemon_atual.hp} de dano no {lider.pokemon_atual.nome}")
            print(f"===== {desafiante.nome} =====")
            print(f"Pokemon atual: {desafiante.pokemon_atual.nome}")
            print(f"HP atual: {desafiante.pokemon_atual.hp}/{desafiante.pokemon_atual.hp_maximo}\nAtaque: {desafiante.pokemon_atual.ataque}\nDefesa: {desafiante.pokemon_atual.defesa}")
            print(f"===== {lider.nome} =====")
            print(f"Pokemon atual: {lider.pokemon_atual.nome}")
            print(f"HP atual: {lider.pokemon_atual.hp}/{lider.pokemon_atual.hp_maximo}\nAtaque: {lider.pokemon_atual.ataque}\nDefesa: {lider.pokemon_atual.defesa}")
    
        # TESTANDO USO DE ITEMS
        case 3:
            pass
        
        case _:
            print("Opção invalida! ")
    encerrar = input(f"Deseja encerrar por aqui, {desafiante.nome}? [S/N]?").strip().upper()
    if encerrar == "S":
        rodando = False
