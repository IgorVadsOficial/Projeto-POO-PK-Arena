# Arena PK

Arena PK é um jogo de batalhas Pokémon por turnos, desenvolvido em Python como
projeto final da disciplina de Programação Orientada a Objetos (POO). A proposta
é construir uma experiência de batalha com treinadores,
habilidades, itens e ginásios, usando Rich para uma interface interativa no
terminal.

> **Status:** projeto em desenvolvimento. A interface e o fluxo completo do
> jogo ainda estão sendo construídos.

## Objetivos do projeto

- Aplicar conceitos de POO em um jogo funcional.
- Usar o diagrama UML como referência para o modelo de domínio.
- Criar uma interface no terminal com Rich, mantendo as regras do jogo separadas
  da apresentação.
- Organizar o projeto em módulos e documentar sua evolução.

## Como será o jogo

O jogador participa de batalhas por turnos, escolhe Pokémon e habilidades,
gerencia itens e enfrenta líderes de ginásio. A batalha acompanha o treinador desafiante, os Pokémon ativos e o turno atual; o ginásio relaciona o líder,
o desafiante e a insígnia em disputa.

## Diagrama UML

O diagrama de classes que orienta o projeto está em
[docs/UML.png](docs/UML.png). O código do domínio deve permanecer coerente com
esse modelo.

| Classe ou interface | Responsabilidade |
| --- | --- |
| `Treinador` | Mantém a equipe, o Pokémon selecionado, o inventário e as insígnias. |
| `Pokemon` | Representa um Pokémon, seus atributos de combate e suas habilidades. |
| `Habilidade` | Define uma ação que pode ser executada durante a batalha. |
| `Item` | Classe abstrata para itens que podem ser usados em um Pokémon. |
| `Atacavel` | Interface para objetos que recebem dano e podem estar vivos. |
| `Batalha` | Controla participantes, Pokémon ativos, turnos e ações de combate. |
| `Ginasio` | Organiza o desafio entre líder e desafiante e a concessão da insígnia. |

O modelo aplica encapsulamento, herança, abstração, polimorfismo e associações
entre objetos. A interface com Rich deve chamar as classes do domínio, sem
concentrar as regras de combate no menu ou na apresentação visual.

## Tecnologias

- **Python 3.9 ou superior**
- **Rich** para estilos, formatação e elementos visuais no terminal
- **Git e GitHub** para controle de versão e colaboração

## Organização

```text
.
├── dominio/              # Classes e regras do jogo, sem dependência da interface
│   ├── batalha.py
│   ├── demo.py
│   ├── habilidades.py
│   ├── itens.py
│   ├── pokemon.py
│   └── treinador.py
├── docs/
│   └── UML.png           # Diagrama de classes
├── diarios/              # Diários individuais do projeto
├── jogo.py               # Ponto de entrada da interface com Rich
└── README.md
```

## Preparação do ambiente

Com Python instalado, crie e ative um ambiente virtual e instale o Rich:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install rich
```

No Windows, ative o ambiente com:

```powershell
.venv\Scripts\Activate.ps1
```

Execute a demonstração atual a partir da raiz do projeto:

```bash
python jogo.py
```

Na interface atual, é possível iniciar o fluxo inicial do jogo, testar
habilidades e sair do menu. O conteúdo exibido pelo terminal é apresentado com
recursos de formatação do Rich, como texto colorido e estilos em negrito.

## Equipe

- [Igor Vinicius](https://github.com/IgorVadsOficial)
- [Guilherme Bernardo](https://github.com/Guilherme-Souza-DTC)
- [Maria Eduarda](https://github.com/EduardaFernandes-Rocha)
