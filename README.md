# Arena PK

Arena PK é um jogo de batalhas Pokémon por turnos, desenvolvido em Python como
projeto final da disciplina de Programação Orientada a Objetos (POO). A proposta
é construir uma experiência de batalha com treinadores,
habilidades, itens e ginásios, usando Pygame para a interface gráfica.

> **Status:** projeto em desenvolvimento. A interface e o fluxo completo do
> jogo ainda estão sendo construídos.

## Objetivos do projeto

- Aplicar conceitos de POO em um jogo funcional.
- Usar o diagrama UML como referência para o modelo de domínio.
- Criar uma interface gráfica com Pygame, mantendo as regras do jogo separadas
  da camada visual.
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
entre objetos. A interface Pygame deve chamar as classes do domínio, sem
concentrar as regras de combate no laço de eventos ou nos elementos visuais.

## Tecnologias

- **Python 3.9 ou superior**
- **Pygame** para a interface gráfica
- **Git e GitHub** para controle de versão e colaboração

## Organização

```text
.
├── dominio/              # Classes e regras do jogo, sem dependência do Pygame
│   ├── batalha.py
│   ├── demo.py
│   ├── habilidades.py
│   ├── pokemon.py
│   └── treinador.py
├── docs/
│   └── UML.png           # Diagrama de classes
├── diarios/              # Diários individuais do projeto
├── jogo.py               # Ponto de entrada previsto para a interface Pygame
└── README.md
```

## Preparação do ambiente

Com Python instalado, crie e ative um ambiente virtual e instale o Pygame:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pygame
```

No Windows, ative o ambiente com:

```powershell
.venv\Scripts\Activate.ps1
```

O ponto de entrada planejado para o jogo é `jogo.py`. A execução completa será
documentada quando a interface e o fluxo jogável estiverem implementados.

## Equipe

- [Igor Vinicius](https://github.com/IgorVadsOficial)
- [Guilherme Bernardo](https://github.com/Guilherme-Souza-DTC)
- [Maria Eduarda](https://github.com/EduardaFernandes-Rocha)
