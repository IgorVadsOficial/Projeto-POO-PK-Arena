# ⚔️ Arena PK

Arena PK é um projeto em Python baseado em batalhas Pokémon por turnos,
desenvolvido como trabalho final da disciplina de Programação Orientada a
Objetos (POO).

O projeto separa as regras do domínio da interface: os módulos em `dominio/`
implementam Pokémon, treinadores, habilidades, itens e o fluxo de batalha,
enquanto `jogo.py` está reservado para uma futura interface do jogo.

> **Status:** domínio e demonstração de batalha implementados. Fluxos
> adicionais, como interface gráfica ou textual completa, ainda estão em
> desenvolvimento.

## ✨ Funcionalidades atuais

- Criação e validação de treinadores e equipes.
- Equipes com até 6 Pokémon e um Pokémon ativo.
- Adição, remoção e seleção de Pokémon.
- Atributos de combate, HP e estado de nocaute.
- Habilidades físicas e especiais com PP, poder e cálculo de dano.
- Habilidades de cura.
- Itens de cura, reviver e restauração de PP.
- Batalhas por turnos entre jogador e adversário controlado pelo computador.
- Ataque, troca de Pokémon, uso de itens e desistência.
- Verificação automática de vencedor e finalização da batalha.

## 🎮 Como funciona

Cada batalha recebe dois treinadores e um Pokémon ativo para cada participante.
Durante o turno do jogador, o menu permite atacar, trocar de Pokémon, usar um
item ou desistir. O adversário escolhe suas ações automaticamente.

O vencedor é determinado quando o oponente perde todos os Pokémon utilizáveis.
A batalha registra o número de turnos e informa o treinador vencedor ao terminar.

## 🧩 Diagrama UML

O diagrama de classes de referência está em
[docs/UML.png](docs/UML.png). Ele orienta o modelo do domínio e continua sendo
utilizado como referência para a evolução do projeto.

| Classe ou interface | Responsabilidade |
| --- | --- |
| `Atacavel` | Interface abstrata para objetos que recebem dano e podem ser nocauteados. |
| `Pokemon` | Mantém atributos, HP, estado de nocaute, habilidades e tipos de combate. |
| `Habilidade` | Representa ataques e cura, incluindo poder, categoria e PP. |
| `Item` | Classe abstrata para itens utilizáveis em Pokémon. |
| `PocaoDeCura` | Recupera uma quantidade fixa de HP. |
| `Reviver` | Restaura um Pokémon nocauteado com parte do HP máximo. |
| `Elixir` | Restaura PP de uma habilidade. |
| `Treinador` | Mantém nome, equipe, Pokémon atual e inventário. |
| `Batalha` | Controla participantes, turnos, ações e vencedor. |

O projeto aplica encapsulamento, herança, abstração e polimorfismo. As classes
do domínio não dependem da interface para executar suas regras.

## 📁 Estrutura do projeto

```text
.
├── dominio/
│   ├── batalha.py         # Fluxo e ações da batalha
│   ├── demo.py            # Demonstração executável da batalha
│   ├── habilidades.py     # Classe e catálogo de habilidades
│   ├── itens.py           # Classe abstrata e itens disponíveis
│   ├── pokemon.py         # Interface Atacavel e classe Pokemon
│   └── treinador.py       # Treinador e gerenciamento da equipe
├── docs/
│   └── UML.png            # Diagrama de classes
├── diarios/               # Diários individuais do projeto
├── jogo.py                # Futuro ponto de entrada da interface
├── LICENSE
└── README.md
```

## 🛠️ Tecnologias

- **Python 3.9 ou superior**
- Módulos padrão da biblioteca Python
- **Git e GitHub** para controle de versão e colaboração

Não há dependências externas obrigatórias para executar o domínio atual.

## ▶️ Executando a demonstração

Na raiz do projeto, execute:

```bash
python3 dominio/demo.py
```

No Windows, utilize:

```powershell
python dominio\demo.py
```

A demonstração cria Ash e Brock, inicia uma batalha com Pikachu, Bulbassauro,
Geodude e Squirtle e solicita as ações do jogador pelo terminal.

O arquivo `jogo.py` está vazio no estado atual e não inicia o jogo sozinho.

## 👥 Equipe

- [Igor Vinicius](https://github.com/IgorVadsOficial)
- [Guilherme Bernardo](https://github.com/Guilherme-Souza-DTC)
- [Maria Eduarda](https://github.com/EduardaFernandes-Rocha)
