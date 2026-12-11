from treinador import *
from pokemon import *
from habilidades import *
from itens import *
import random
from time import sleep
from rich import print
from rich.table import Table
from rich.progress import Progress
from rich.console import Console
from rich.rule import Rule
from rich.panel import Panel
from rich.align import Align
from rich.prompt import Prompt


class Batalha:
    def __init__(
        self,
        turnos: int,
        participantes: list[Treinador],
        pokemons_ativos: list[Pokemon],
        atacante_atual: Treinador,
        finalizada: bool,
    ):

        # Verifica e avisa se tem a quantidade certa de treinadores.
        if len(participantes) != 2:
            raise ValueError("Deve ter exatamente dois treinadores.")

        # Verifica e avisa se tem a quantidade certa de pokemons ativos.
        if len(pokemons_ativos) != 2:
            raise ValueError("Deve haver um Pokémon ativo para cada treinador.")

        # Verifica e avisa se o treinador está na batalha atual.
        if atacante_atual not in participantes:
            raise ValueError("O treinador atual deve participar da batalha.")

        # Verifica se cada Pokémon ativo pertence à equipe do treinador correspondente.
        for i, treinador in enumerate(participantes):
            pokemon = pokemons_ativos[i]

            if pokemon not in treinador.pokemons:
                raise ValueError("O Pokémon ativo não pertence à equipe.")

            # Verifica se o Pokémon ativo está nocauteado.
            if pokemon.nocauteado or pokemon.hp <= 0:
                raise ValueError("O Pokémon ativo está nocauteado.")

            treinador.selecionar_pokemon(pokemon)

        self.__turnos = turnos
        self.__participantes = participantes
        self.__pokemons_ativos = pokemons_ativos
        self.__turno_atual = atacante_atual
        self.__finalizada = finalizada
        self.__vencedor = None

        # Primeiro treinador: jogador.
        # Segundo treinador: adversário controlado pelo computador.
        self.__jogador = participantes[0]
        self.__adversario = participantes[1]

    @property
    def turnos(self):
        return self.__turnos

    @property
    def participantes(self):
        return self.__participantes

    @property
    def pokemons_ativos(self):
        return self.__pokemons_ativos

    @property
    def atacante_atual(self):
        return self.__turno_atual

    @property
    def finalizada(self):
        return self.__finalizada

    @property
    def vencedor(self):
        return self.__vencedor

    # Executa o fluxo principal da batalha, alternando os turnos até definir um vencedor.
    def iniciar_batalha(self):

        # Inicializa como turno um e o status de finalizada como falso.
        self.__turnos = 1
        self.__finalizada = False

        console.print(
            Align.center(
                Panel(
                    Align.center("[bold yellow]BATALHA POKÉMON![/bold yellow]"),
                    border_style="yellow",
                    width=80,
                )
            )
        )

        # No inicio do loop verifica se a partida foi finalizada.
        while not self.__finalizada:

            # Informa turno atual da partida.

            console.print()
            console.print(
                Rule(f"[bold cyan]TURNO {self.__turnos}[/bold cyan]", style="cyan"),
                width=55,
            )
            passos = 20
            with Progress(console=console, transient=True) as progresso:
                tarefa = progresso.add_task("[cyan]Preparando turno...", total=passos)
                for _ in range(passos):
                    sleep(0.1)
                    progresso.advance(tarefa)

            # Mostra os dados dos dois participantes.
            self.mostrar_status()

            # Compara as equipes dos participantes e define o vencedor e o fim da batalha.
            self.verificar_vencedor()

            if self.__finalizada:
                break

            if self.__turno_atual == self.__jogador:
                self.turno_jogador()  # Exibe o menu de ações do jogador e repete até ele atacar, trocar, usar item ou desistir.

            else:
                self.turno_adversario()  # Faz o adversário escolher automaticamente uma habilidade ou trocar de Pokémon.

            # Verifica se houve um vencedor depois do turno do adversário.
            if not self.__finalizada:
                self.verificar_vencedor()

            # Alterna o treinador que realizará a próxima ação.
            if not self.__finalizada:

                if self.__turno_atual == self.__jogador:
                    self.__turno_atual = self.__adversario
                else:
                    self.__turno_atual = self.__jogador
                    self.__turnos += 1

        # Exibe o encerramento da batalha, o vencedor e o total de turnos realizados.
        self.finalizar_batalha()

    # Mostra na tela o estado dos treinadores, dos Pokémon ativos e das equipes.
    def mostrar_status(self):

        print("\n")
        console.print(
            Rule("[bold green]STATUS[/bold green]", align="center", style="bold"),
            width=55,
        )

        tabela = Table(show_lines=True)
        tabela.add_column("Treinador", style="bold")
        tabela.add_column("Pokémon", justify="center")
        tabela.add_column("HP", justify="center")
        tabela.add_column("Equipe", justify="left")

        for treinador in self.__participantes:

            pokemon = treinador.pokemon_atual

            equipe = []

            for p in treinador.pokemons:
                if p.nocauteado or p.hp <= 0:
                    estado = "[red]Nocauteado[/red]"
                else:
                    if p.hp == p.hp_maximo:
                        cor = "green"
                    elif p.hp < p.hp_maximo and p.hp > (p.hp_maximo / 2):
                        cor = "yellow"
                    elif p.hp < (p.hp_maximo / 2):
                        cor = "red"
                    estado = (
                        f"[bold {cor}]{p.hp}[/bold {cor}]/{p.hp_maximo} [red]HP[/red]"
                    )

                equipe.append(f"{p.nome}: {estado}")

            tabela.add_row(
                f"[bold green]{treinador.nome}[/bold green]",
                f"[bold yellow]{pokemon.nome}[/bold yellow]",
                f"[bold {cor}]{pokemon.hp}[/bold {cor}]/{pokemon.hp_maximo}",
                "\n".join(equipe),
            )

        console.print(tabela)

        console.print(
            Rule("[bold green]X[/bold green]", align="center", style="bold"), width=55
        )

    # Verifica se um treinador ainda possui algum Pokémon vivo e não nocauteado.
    def treinador_tem_pokemons(self, treinador):

        for pokemon in treinador.pokemons:
            # Se o treinador ainda tiver um pokémon usavel(não nocauteado) retorna verdadeiro.
            if pokemon.hp > 0 and not pokemon.nocauteado:
                return True

        return False

    # Compara as equipes dos participantes e define o vencedor e o fim da batalha.
    def verificar_vencedor(self):

        for treinador in self.__participantes:
            # Se um dos treinadores tiver com toda a sua equipe nocauteada o oponente recebe a vitoria, finaliza a partida e retorna o vencedor.
            if not self.treinador_tem_pokemons(treinador):

                if treinador == self.__jogador:
                    self.__vencedor = self.__adversario
                else:
                    self.__vencedor = self.__jogador

                self.__finalizada = True

                return self.__vencedor

        return None

    # Exibe o menu de ações do jogador e repete até ele atacar, trocar, usar item ou desistir.
    def turno_jogador(self):

        treinador = self.__jogador

        while not self.__finalizada:

            menu = Table(show_header=False, box=None, padding=(0, 1))
            menu.add_column("Opção", style="bold cyan", justify="center")
            menu.add_column("Ação", style="white")
            menu.add_row("1", "Atacar")
            menu.add_row("2", "Trocar Pokémon")
            menu.add_row("3", "Usar item")
            menu.add_row("4", "Desistir")

            console.print()
            console.print(
                Panel(
                    menu,
                    title=f"[bold green]Turno de {treinador.nome}[/bold green]",
                    subtitle=f"Pokémon atual: [bold]{treinador.pokemon_atual.nome}[/bold]",
                    title_align="center",
                    subtitle_align="center",
                    border_style="green",
                    expand=False,
                    padding=(1, 4),
                )
            )

            escolha = Prompt.ask(
                "\n[bold]Escolha uma ação[/bold]", choices=["1", "2", "3", "4"]
            )

            if escolha == "1":

                with console.status(
                    "[cyan]Preparando ataque...[/cyan]", spinner="dots"
                ):
                    sleep(1)

                if self.selecionar_habilidade(treinador):
                    return

            elif escolha == "2":

                if self.selecionar_troca(treinador):
                    with console.status(
                        "[cyan]Troca de Pokémon concluída...[/cyan]", spinner="dots"
                    ):
                        sleep(1)
                    return

            elif escolha == "3":

                if self.selecionar_item(treinador):
                    with console.status(
                        "[cyan]Uso do item concluído...[/cyan]", spinner="dots"
                    ):
                        sleep(1)
                    return

            elif escolha == "4":

                console.print(
                    Panel(
                        f"[bold red]{treinador.nome} desistiu da batalha![/bold red]",
                        title="[bold red]DESISTÊNCIA[/bold red]",
                        border_style="red",
                        expand=False,
                    )
                )

                self.__vencedor = self.__adversario
                self.__finalizada = True

                with console.status(
                    "[cyan]Finalizando a batalha...[/cyan]", spinner="dots"
                ):
                    sleep(1)
                return

            else:
                console.print(
                    Panel("Opção inválida!", border_style="red", expand=False)
                )

    # Lista as habilidades do Pokémon ativo e valida a habilidade escolhida pelo treinador.
    def selecionar_habilidade(self, treinador):

        pokemon = treinador.pokemon_atual

        console.print()
        console.print(
            Rule(
                "[bold violet]HABILIDADES[/bold violet]", align="center", style="bold"
            ),
            width=55,
        )

        tabela = Table(show_header=True, header_style="bold")
        tabela.add_column("#", style="bold cyan", justify="center")
        tabela.add_column("Habilidade")
        tabela.add_column("PP", justify="center")

        for i, habilidade in enumerate(pokemon.habilidades):

            # Sem PP suficiente: linha apagada e PP em vermelho.
            if habilidade.pp_atual < habilidade.pp_custo:
                nome = f"[bold]{habilidade.nome}[/bold]"
                cor = "red"
            else:
                nome = habilidade.nome
                proporcao = habilidade.pp_atual / habilidade.pp_maximo
                cor = "green"

            tabela.add_row(
                str(i + 1),
                nome,
                f"[{cor}]{habilidade.pp_atual}/{habilidade.pp_maximo}[/{cor}]",
            )

        # Opção para voltar ao menu sem atacar.
        tabela.add_row("0", "[bold]Voltar[/bold]", "")

        console.print(tabela)

        # O Prompt só aceita valores da lista, então não precisa validar na mão.
        opcoes = []
        for n in range(len(pokemon.habilidades) + 1):
            opcoes.append(str(n))
        entrada = Prompt.ask("[bold]Escolha uma habilidade[/bold]", choices=opcoes)

        if entrada == "0":
            return False

        habilidade = pokemon.habilidades[int(entrada) - 1]

        # Verifica se há PP suficiente para executar a habilidade.
        if habilidade.pp_atual < habilidade.pp_custo:
            console.print("[bold red]PP insuficiente![/bold red]")
            return False

        # Só se passar pelas verificações acontece a ação.
        return self.executar_ataque(habilidade)

    # Executa uma habilidade escolhida, aplicando-a ao alvo correto e gastando o PP necessário.
    def executar_ataque(self, habilidade):

        if self.__turno_atual == self.__jogador:
            atacante = self.__jogador.pokemon_atual
            defensor = self.__adversario.pokemon_atual
            cor = "green"
        else:
            atacante = self.__adversario.pokemon_atual
            defensor = self.__jogador.pokemon_atual
            cor = "red"

        # Verifica se o Pokémon atacante está nocauteado.
        if atacante.nocauteado or atacante.hp <= 0:
            print("[bold red]Este Pokémon está nocauteado![/bold red]")
            return False

        # Verifica se o Pokémon defensor está nocauteado.
        if defensor.nocauteado or defensor.hp <= 0:
            print("[bold blue]O Pokémon adversário está nocauteado![/bold blue]")
            return False

        # Confere se o Pokémon tem essa habilidade escolhida.
        if habilidade not in atacante.habilidades:
            print("[bold red]Este Pokémon não possui essa habilidade![/bold red]")
            return False

        # Confere se ainda existe PP de golpe para usar.
        if habilidade.pp_atual < habilidade.pp_custo:
            print("[bold red]PP insuficiente![/bold red]")
            return False

        # Cura e ataque têm ícone, cor e título diferentes.
        if habilidade.categoria == "cura":
            icone = ""
            titulo = "CURA"
            cor_golpe = "green"
        else:
            icone = ""
            titulo = "ATAQUE"
            cor_golpe = "yellow"

        # Pausa entre a escolha da habilidade e a ação do Pokémon.
        with console.status(
            f"[cyan]{atacante.nome} está se preparando para {habilidade.nome}...",
            spinner="dots",
        ):
            sleep(2.5)

        # Mostra na tela o golpe escolhido pelo atacante.
        print(
            Panel(
                f"{icone} [bold {cor}]{atacante.nome}[/bold {cor}] usou "
                f"[bold {cor_golpe}]{habilidade.nome}[/bold {cor_golpe}]!",
                title=f"[bold {cor}]{titulo}[/bold {cor}]",
                subtitle=f"[dim]PP: {habilidade.pp_atual}/{habilidade.pp_maximo}[/dim]",
                title_align="center",
                subtitle_align="right",
                border_style=cor,
                expand=False,
                padding=(0, 3),
            )
        )

        # Habilidades de cura devem beneficiar o próprio Pokémon.
        if habilidade.categoria == "cura":
            atacante.atacar(habilidade, atacante)
        else:
            atacante.atacar(habilidade, defensor)

        # Se o defensor foi nocauteado pelo golpe, verifica vencedor ou chama o próximo Pokémon.
        if defensor.nocauteado:
            print(
                Panel(
                    f"[bold white]{defensor.nome}[/bold white] foi nocauteado!",
                    title="[bold red]NOCAUTE[/bold red]",
                    border_style="red",
                    style="on grey11",
                    expand=False,
                    padding=(1, 4),
                )
            )

            self.verificar_vencedor()

            if not self.__finalizada:
                with console.status(
                    "[cyan]Preparando o próximo Pokémon...[/cyan]", spinner="dots"
                ):
                    sleep(2)

                for treinador in self.__participantes:
                    if defensor in treinador.pokemons:
                        self.preparar_proximo_pokemon(treinador)
                        break

        with console.status(
            f"[cyan]Ataque de {atacante.nome} concluído...[/cyan]", spinner="dots"
        ):
            sleep(2)

        return True

    # Lista todos os Pokémon da equipe e permite ao treinador escolher um substituto.
    def selecionar_troca(self, treinador):

        console.print()
        console.print(
            Rule("[bold blue]EQUIPE[/bold blue]", align="center", style="bold"),
            width=55,
        )

        tabela = Table(show_header=True, header_style="bold")
        tabela.add_column("#", style="bold cyan", justify="right")
        tabela.add_column("Pokémon")
        tabela.add_column("Estado")

        for i, pokemon in enumerate(treinador.pokemons):

            # Marca o Pokémon que já está em campo.
            if pokemon is treinador.pokemon_atual:
                atual = " [dim](em campo)[/dim]"
            else:
                atual = ""

            if pokemon.nocauteado or pokemon.hp <= 0:
                nome = f"[dim]{pokemon.nome}[/dim]{atual}"
                estado = "[red]Nocauteado[/red]"
            else:
                nome = f"{pokemon.nome}{atual}"
                estado = f"[green]Disponível[/green] [dim]({pokemon.hp}/{pokemon.hp_maximo} HP)[/dim]"

            tabela.add_row(str(i + 1), nome, estado)

        # Opção para voltar ao menu sem trocar.
        tabela.add_row("0", "[dim]Voltar[/dim]", "")

        console.print(tabela)

        opcoes = []
        for n in range(len(treinador.pokemons) + 1):
            opcoes.append(str(n))
        entrada = Prompt.ask("[bold]Escolha um Pokémon[/bold]", choices=opcoes)

        if entrada == "0":
            return False

        novo = treinador.pokemons[int(entrada) - 1]

        return self.trocar_pokemon(novo)

    # Valida e efetiva a troca do Pokémon ativo pelo Pokémon escolhido da equipe.
    def trocar_pokemon(self, novo: Pokemon):

        treinador = self.__turno_atual

        indice = 0
        for i in range(len(self.__participantes)):
            if self.__participantes[i] == treinador:
                indice = i
                break

        # Verifica e avisa que o pokémon não está na equipe do treinador.
        if novo not in treinador.pokemons:
            print("[bold red]Este Pokémon não pertence à equipe![/bold red]")
            return False

        # Verifica e avisa se o pokémon está disponivel.
        if novo.nocauteado or novo.hp <= 0:
            print("[bold red]Este Pokémon está nocauteado![/bold red]")
            return False

        # Verifica se o novo pokémon não é o mesmo que já está em campo.
        if novo == self.__pokemons_ativos[indice]:
            print("[bold yellow]Este Pokémon já está ativo![/bold yellow]")
            return False

        treinador.selecionar_pokemon(novo)

        self.__pokemons_ativos[indice] = novo

        # Verde para o jogador, vermelho para o adversário.
        if treinador == self.__jogador:
            cor = "green"
        else:
            cor = "red"

        print(
            Panel(
                f"[bold {cor}]{novo.nome}[/bold {cor}] entrou na batalha!",
                title=f"[bold {cor}]TROCA[/bold {cor}]",
                subtitle=f"[dim]{novo.hp}/{novo.hp_maximo} HP[/dim]",
                title_align="left",
                subtitle_align="right",
                border_style=cor,
                expand=False,
                padding=(0, 3),
            )
        )

        return True

    # Solicita ao jogador ou escolhe aleatoriamente o próximo Pokémon disponível após um nocaute.
    def preparar_proximo_pokemon(self, treinador):

        disponiveis = []
        for p in treinador.pokemons:
            if p.hp > 0 and not p.nocauteado:
                disponiveis.append(p)

        if not disponiveis:
            self.verificar_vencedor()
            return

        print(
            Panel(
                f"[bold]{treinador.nome}[/bold] precisa escolher outro Pokémon.",
                title="[bold yellow]POKÉMON NOCAUTEADO[/bold yellow]",
                border_style="yellow",
                expand=False,
            )
        )

        with console.status(
            "[cyan]Preparando o próximo Pokémon...[/cyan]", spinner="dots"
        ):
            sleep(2)

        if treinador == self.__jogador:

            tabela = Table(show_header=True, header_style="bold cyan", show_lines=True)
            tabela.add_column("Opção", justify="center", style="bold")
            tabela.add_column("Pokémon", style="green")
            tabela.add_column("HP", justify="right")

            for i, pokemon in enumerate(disponiveis, start=1):
                tabela.add_row(
                    str(i), pokemon.nome, f"{pokemon.hp}/{pokemon.hp_maximo}"
                )

            print(tabela)
            opcoes = []
            for opcao in range(1, len(disponiveis) + 1):
                opcoes.append(str(opcao))
            escolha = (
                int(
                    Prompt.ask(
                        "[bold]Escolha seu próximo Pokémon[/bold]", choices=opcoes
                    )
                )
                - 1
            )
            novo = disponiveis[escolha]

        else:
            novo = random.choice(disponiveis)

        treinador.selecionar_pokemon(novo)

        indice = 0
        for i in range(len(self.__participantes)):
            if self.__participantes[i] == treinador:
                indice = i
                break

        self.__pokemons_ativos[indice] = novo

        if treinador == self.__jogador:
            cor = "green"
        else:
            cor = "red"
        print(
            Panel(
                f"[bold {cor}]{novo.nome}[/bold {cor}] entrou na batalha!",
                title=f"[bold {cor}]NOVO POKÉMON[/bold {cor}]",
                subtitle=f"[dim]{novo.hp}/{novo.hp_maximo} HP[/dim]",
                border_style=cor,
                expand=False,
            )
        )

    # Lista os itens disponíveis no inventário e permite escolher um item e, quando necessário, um alvo.
    def selecionar_item(self, treinador):

        inventario = []
        for item in treinador.inventario:
            if item.quantidade > 0:
                inventario.append(item)

        if not inventario:
            print(
                Panel(
                    "Seu inventário está vazio!",
                    title="[bold yellow]INVENTÁRIO[/bold yellow]",
                    border_style="yellow",
                    expand=False,
                )
            )
            return False

        tabela = Table(
            title="Inventário",
            show_header=True,
            header_style="bold cyan",
            show_lines=True,
        )
        tabela.add_column("Opção", justify="center", style="bold")
        tabela.add_column("Item", style="green")
        tabela.add_column("Quantidade", justify="right")
        for i, item in enumerate(inventario, start=1):
            tabela.add_row(str(i), type(item).__name__, str(item.quantidade))
        print(tabela)

        opcoes = []
        for opcao in range(1, len(inventario) + 1):
            opcoes.append(str(opcao))
        escolha = int(Prompt.ask("[bold]Escolha um item[/bold]", choices=opcoes)) - 1

        item = inventario[escolha]

        habilidade = None
        alvo = None

        # O Reviver permite escolher um Pokémon nocauteado da equipe,
        # inclusive quando ele não é o Pokémon ativo.
        if isinstance(item, Reviver):
            nocauteados = []
            for pokemon in treinador.pokemons:
                if pokemon.nocauteado or pokemon.hp <= 0:
                    nocauteados.append(pokemon)

            if not nocauteados:
                print(
                    Panel(
                        "Nenhum Pokémon da equipe está nocauteado.",
                        border_style="yellow",
                        expand=False,
                    )
                )
                return False

            tabela_alvos = Table(
                title="Pokémon nocauteados", show_header=True, header_style="bold cyan"
            )
            tabela_alvos.add_column("Opção", justify="center", style="bold")
            tabela_alvos.add_column("Pokémon", style="red")
            for i, pokemon in enumerate(nocauteados, start=1):
                tabela_alvos.add_row(str(i), pokemon.nome)
            print(tabela_alvos)
            opcoes_alvo = []
            for opcao in range(1, len(nocauteados) + 1):
                opcoes_alvo.append(str(opcao))
            escolha_alvo = (
                int(Prompt.ask("[bold]Escolha o Pokémon[/bold]", choices=opcoes_alvo))
                - 1
            )

            alvo = nocauteados[escolha_alvo]

        # Elixir precisa de uma habilidade como alvo.
        if isinstance(item, Elixir):

            pokemon = treinador.pokemon_atual

            tabela_habilidades = Table(
                title=f"Habilidades de {pokemon.nome}",
                show_header=True,
                header_style="bold cyan",
            )
            tabela_habilidades.add_column("Opção", justify="center", style="bold")
            tabela_habilidades.add_column("Habilidade", style="green")
            tabela_habilidades.add_column("PP", justify="right")
            for i, h in enumerate(pokemon.habilidades, start=1):
                tabela_habilidades.add_row(
                    str(i), h.nome, f"{h.pp_atual}/{h.pp_maximo}"
                )
            print(tabela_habilidades)
            opcoes_habilidade = []
            for opcao in range(1, len(pokemon.habilidades) + 1):
                opcoes_habilidade.append(str(opcao))
            escolha_habilidade = (
                int(
                    Prompt.ask(
                        "[bold]Escolha a habilidade[/bold]", choices=opcoes_habilidade
                    )
                )
                - 1
            )

            habilidade = pokemon.habilidades[escolha_habilidade]

        return self.usar_item(item, habilidade, alvo)

    # Confirma que o item pertence ao treinador atual e chama o metodo de usar_item.
    def usar_item(
        self, item: Item, habilidade: Habilidade = None, alvo: Pokemon = None
    ):

        treinador = self.__turno_atual

        if item not in treinador.inventario:
            print(
                Panel(
                    "Este item não está no inventário!",
                    title="[bold red]ERRO[/bold red]",
                    border_style="red",
                    expand=False,
                )
            )
            return False

        sucesso = treinador.usar_item(item, habilidade, alvo)
        if sucesso:
            if alvo is not None:
                destino = alvo
            else:
                destino = treinador.pokemon_atual

            if destino is not None:
                texto_destino = f" em [bold green]{destino.nome}[/bold green]"
            else:
                texto_destino = ""
            print(
                Panel(
                    f"[bold green]{type(item).__name__}[/bold green] usado{texto_destino}.",
                    title="[bold green]ITEM USADO[/bold green]",
                    border_style="green",
                    expand=False,
                )
            )
        else:
            print(
                Panel(
                    f"Não foi possível usar [bold]{type(item).__name__}[/bold].",
                    title="[bold red]USO FALHOU[/bold red]",
                    border_style="red",
                    expand=False,
                )
            )
        return sucesso

    # Faz o adversário escolher automaticamente uma habilidade ou trocar de Pokémon.
    def turno_adversario(self):

        treinador = self.__adversario
        pokemon = treinador.pokemon_atual

        print(
            Panel(
                f"[bold]{pokemon.nome}[/bold] está se preparando para atacar!",
                title=f"[bold red]TURNO DE {treinador.nome.upper()}[/bold red]",
                border_style="red",
                expand=False,
            )
        )
        with console.status("[cyan]Adversário pensando...", spinner="dots"):
            sleep(2.5)

        habilidades_disponiveis = []
        for h in pokemon.habilidades:
            if h.pp_atual >= h.pp_custo:
                habilidades_disponiveis.append(h)

        if habilidades_disponiveis:

            habilidade = random.choice(habilidades_disponiveis)

            print(
                Panel(
                    f"[bold red]{treinador.nome}[/bold red] escolheu [bold yellow]{habilidade.nome}[/bold yellow]!",
                    title="[bold red]AÇÃO DO ADVERSÁRIO[/bold red]",
                    border_style="red",
                    expand=False,
                )
            )

            self.executar_ataque(habilidade)

        else:

            print(
                Panel(
                    f"[bold]{pokemon.nome}[/bold] não possui PP suficiente!",
                    title="[bold yellow]SEM PP[/bold yellow]",
                    border_style="yellow",
                    expand=False,
                )
            )

            disponiveis = []
            for p in treinador.pokemons:
                if p != pokemon and p.hp > 0 and not p.nocauteado:
                    disponiveis.append(p)

            if disponiveis:

                novo = random.choice(disponiveis)

                print(
                    Panel(
                        f"{treinador.nome} decidiu trocar para [bold red]{novo.nome}[/bold red]!",
                        title="[bold red]TROCA DO ADVERSÁRIO[/bold red]",
                        border_style="red",
                        expand=False,
                    )
                )

                self.trocar_pokemon(novo)

            else:
                print(
                    Panel(
                        "O adversário não possui ações disponíveis!",
                        border_style="yellow",
                        expand=False,
                    )
                )

    # Exibe o encerramento da batalha, o vencedor e o total de turnos realizados.
    def finalizar_batalha(self):

        vencedor = (
            f"[bold green]{self.__vencedor.nome}[/bold green]"
            if self.__vencedor is not None
            else "[bold yellow]Sem vencedor[/bold yellow]"
        )
        resumo = Table(show_header=False, box=None, padding=(0, 1))
        resumo.add_column(style="bold cyan")
        resumo.add_column()
        resumo.add_row("Vencedor", vencedor)
        resumo.add_row("Total de turnos", str(self.__turnos))
        print(
            Panel(
                resumo,
                title="[bold yellow]FIM DA BATALHA![/bold yellow]",
                border_style="yellow",
                expand=False,
                padding=(1, 3),
            )
        )


console = Console()
