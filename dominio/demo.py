from pokemon import *
from habilidades import *
from treinador import *
from batalha import *
from itens import *
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

console = Console()

arranhao_pikachu = Habilidade("Arranhão", "normal", "ataque", 40, 100, 35)
choque_do_trovao_pikachu = Habilidade(
    "Choque do Trovão", "eletrico", "ataque especial", 40, 100, 30
)
cauda_de_ferro_pikachu = Habilidade("Cauda de Ferro", "aco", "ataque", 100, 75, 15)
raio_pikachu = Habilidade("Raio", "eletrico", "ataque especial", 90, 100, 15)

investida_bulbassauro = Habilidade("Investida", "normal", "ataque", 40, 100, 35)
chicote_de_vinha_bulbassauro = Habilidade(
    "Chicote de Vinha", "grama", "ataque", 45, 100, 25
)
acido_bulbassauro = Habilidade("Ácido", "veneno", "ataque especial", 40, 100, 30)
folha_navalha_bulbassauro = Habilidade("Folha Navalha", "grama", "ataque", 55, 95, 25)

investida_squirtle = Habilidade("Investida", "normal", "ataque", 40, 100, 35)
jato_de_agua_squirtle = Habilidade(
    "Jato d'Água", "agua", "ataque especial", 40, 100, 25
)
mordida_squirtle = Habilidade("Mordida", "sombrio", "ataque", 60, 100, 25)
hidro_bomba_squirtle = Habilidade("Hidro Bomba", "agua", "ataque especial", 110, 80, 5)

lancamento_de_pedras_geodude = Habilidade(
    "Lançamento de Pedras", "pedra", "ataque", 50, 90, 15
)
deslizamento_de_pedras_geodude = Habilidade(
    "Deslizamento de Pedras", "pedra", "ataque", 75, 90, 10
)
terremoto_geodude = Habilidade("Terremoto", "terrestre", "ataque", 100, 100, 10)
pancada_brusca_geodude = Habilidade("Pancada Brusca", "normal", "ataque", 80, 75, 20)

ataque_rapido_pidgey = Habilidade("Ataque Rápido", "normal", "ataque", 40, 100, 30)
pancada_pidgey = Habilidade("Pancada", "normal", "ataque", 40, 100, 35)
investida_pidgey = Habilidade("Investida", "normal", "ataque", 40, 100, 35)
corte_pidgey = Habilidade("Corte", "normal", "ataque", 70, 100, 20)

brasa_charmander = Habilidade("Brasa", "fogo", "ataque especial", 40, 100, 30)
presa_de_fogo_charmander = Habilidade(
    "Presa de Fogo", "fogo", "ataque especial", 65, 100, 20
)
lanca_chamas_charmander = Habilidade(
    "Lança-Chamas", "fogo", "ataque especial", 90, 100, 15
)
giro_de_fogo_charmander = Habilidade(
    "Giro de Fogo", "fogo", "ataque especial", 35, 85, 15
)

jato_de_agua_psyduck = Habilidade("Jato d'Água", "agua", "ataque especial", 40, 100, 25)
pistola_de_agua_psyduck = Habilidade(
    "Pistola d'Água", "agua", "ataque especial", 40, 100, 25
)
mordida_psyduck = Habilidade("Mordida", "sombrio", "ataque", 60, 100, 25)
cabecada_psyduck = Habilidade("Cabeçada", "normal", "ataque", 70, 100, 15)

pistola_de_agua_staryu = Habilidade(
    "Pistola d'Água", "agua", "ataque especial", 40, 100, 25
)
cauda_dagua_staryu = Habilidade("Cauda d'Água", "agua", "ataque", 90, 90, 10)
hidro_bomba_staryu = Habilidade("Hidro Bomba", "agua", "ataque especial", 110, 80, 5)
recuperacao_staryu = Habilidade("Recuperação", "normal", "cura", 0.5, 0, 10)

jato_de_agua_starmie = Habilidade("Jato d'Água", "agua", "ataque especial", 40, 100, 25)
hidro_bomba_starmie = Habilidade("Hidro Bomba", "agua", "ataque especial", 110, 80, 5)
cauda_dagua_starmie = Habilidade("Cauda d'Água", "agua", "ataque", 90, 90, 10)
recuperacao_starmie = Habilidade("Recuperação", "normal", "cura", 0.5, 0, 10)

pikachu = Pokemon(
    nome="Pikachu",
    tipos=["eletrico"],
    hp_maximo=35,
    ataque=55,
    defesa=30,
    ataque_especial=50,
    defesa_especial=40,
    velocidade=90,
    habilidades=[
        arranhao_pikachu,
        choque_do_trovao_pikachu,
        cauda_de_ferro_pikachu,
        raio_pikachu,
    ],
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
    habilidades=[
        investida_bulbassauro,
        chicote_de_vinha_bulbassauro,
        acido_bulbassauro,
        folha_navalha_bulbassauro,
    ],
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
    habilidades=[
        investida_squirtle,
        jato_de_agua_squirtle,
        mordida_squirtle,
        hidro_bomba_squirtle,
    ],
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
    habilidades=[
        lancamento_de_pedras_geodude,
        deslizamento_de_pedras_geodude,
        terremoto_geodude,
        pancada_brusca_geodude,
    ],
)

pidgey = Pokemon(
    nome="Pidgey",
    tipos=["normal", "voador"],
    hp_maximo=40,
    ataque=45,
    defesa=40,
    ataque_especial=35,
    defesa_especial=35,
    velocidade=56,
    habilidades=[ataque_rapido_pidgey, pancada_pidgey, investida_pidgey, corte_pidgey],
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
    habilidades=[
        brasa_charmander,
        presa_de_fogo_charmander,
        lanca_chamas_charmander,
        giro_de_fogo_charmander,
    ],
)

psyduck = Pokemon(
    nome="Psyduck",
    tipos=["agua"],
    hp_maximo=50,
    ataque=52,
    defesa=48,
    ataque_especial=65,
    defesa_especial=50,
    velocidade=55,
    habilidades=[
        jato_de_agua_psyduck,
        pistola_de_agua_psyduck,
        mordida_psyduck,
        cabecada_psyduck,
    ],
)

staryu = Pokemon(
    nome="Staryu",
    tipos=["agua"],
    hp_maximo=30,
    ataque=45,
    defesa=55,
    ataque_especial=70,
    defesa_especial=55,
    velocidade=85,
    habilidades=[
        pistola_de_agua_staryu,
        cauda_dagua_staryu,
        hidro_bomba_staryu,
        recuperacao_staryu,
    ],
)

starmie = Pokemon(
    nome="Starmie",
    tipos=["agua", "psiquico"],
    hp_maximo=60,
    ataque=75,
    defesa=85,
    ataque_especial=100,
    defesa_especial=85,
    velocidade=115,
    habilidades=[
        jato_de_agua_starmie,
        hidro_bomba_starmie,
        cauda_dagua_starmie,
        recuperacao_starmie,
    ],
)

ash = Treinador(
    nome="Ash",
    inventario=[
        PocaoDeCura(quantidade=2),
        Reviver(quantidade=1),
    ],
    pokemons=[pikachu, squirtle, charmander],
    pokemon_atual=pikachu,
)

brock = Treinador(
    nome="Brock",
    inventario=[],
    pokemons=[geodude, bulbassauro, pidgey],
    pokemon_atual=geodude,
)

misty = Treinador(
    nome="Misty",
    inventario=[],
    pokemons=[psyduck, staryu, starmie],
    pokemon_atual=psyduck,
)

batalha = Batalha(
    turnos=1,
    participantes=[ash, brock],
    pokemons_ativos=[pikachu, geodude],
    atacante_atual=ash,
    finalizada=False,
)

batalha_misty = Batalha(
    turnos=1,
    participantes=[ash, misty],
    pokemons_ativos=[pikachu, psyduck],
    atacante_atual=ash,
    finalizada=False,
)



console.print(
            Align.center(
                Panel(
                    Align.center("[bold yellow]DEMO BATALHA POKÉMON![/bold yellow]"),
                    border_style="yellow",
                    width=80,
                )
            )
        )
while True:
    opcoes = Table(show_header=True, header_style="bold cyan", show_lines=True)
    opcoes.add_column("Opção", justify="center", style="bold")
    opcoes.add_column("Adversário", style="white")
    opcoes.add_row("1", "Brock")
    opcoes.add_row("2", "Misty")
    opcoes.add_row("3", "Encerrar demo")
    console.print(
        Panel(
            opcoes,
            title="[bold]Quem você quer enfrentar?[/bold]",
            border_style="cyan",
            expand=False,
        )
    )

    escolha = Prompt.ask("[bold]Escolha uma opção[/bold]", choices=["1", "2", "3"])

    if escolha == "1":
        batalha.iniciar_batalha()
        break
    elif escolha == "2":
        batalha_misty.iniciar_batalha()
        break
    elif escolha == "3":
        console.print(
            Panel(
                "[bold yellow]Demo encerrada.[/bold yellow]",
                border_style="yellow",
                expand=False,
            )
        )
        break
