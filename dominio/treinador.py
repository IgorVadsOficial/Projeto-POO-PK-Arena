from abc import ABC, abstractmethod
from pokemon import *


# Classe Abstrata.
class Item(ABC):
    def __init__(self, nome: str, quantidade: int):
        self.__nome = nome
        self.__quantidade = quantidade

    @property
    def quantidade(self) -> int:
        return self.__quantidade

    # O max(0, valor) impede que a quantidade de itens fique abaixo de 0.
    @quantidade.setter
    def quantidade(self, valor: int):
        self.__quantidade = max(0, valor)

    # Metodo abstrato para ser instanciado dentro da classe filha de Item.
    @abstractmethod
    def usar(self, alvo: Pokemon):
        pass


class Treinador:
    def __init__(
        self,
        nome: str,
        insignias: int,
        inventario: list[Item],
        pokemons: list[Pokemon],
        pokemon_atual: Pokemon,
    ):
        # Avisa se o nome está vazio e gera um erro e interrompe a execução normal do código.
        if nome is None or nome.strip() == "":
            raise ValueError("O nome do treinador não pode ficar vazio.")
        # Avisa que a equipe não pode ser menor que 1 e nem maior que 6 e gera um erro e interrompe a execução normal do código.
        if len(pokemons) < 1 or len(pokemons) > 6:
            raise ValueError("A equipe deve ter entre 1 e 6 Pokémons.")
        # Avisa se o pokémon atual não está na equipe e gera um erro e interrompe a execução normal do código.
        if pokemon_atual not in pokemons:
            raise ValueError("O Pokémon atual deve pertencer à equipe.")

        self.__nome = nome
        # O max(0, insignias) impede que a quantidade de insignias fique abaixo de 0.
        self.__insignias = max(0, insignias)
        self.__inventario = inventario
        self.__pokemons = pokemons
        self.__pokemon_atual = pokemon_atual

    @property
    def nome(self):
        return self.__nome
    
    @nome.setter
    def nome(self,nome):
        self.__nome = nome

    @property
    def pokemon_atual(self):
        return self.__pokemon_atual

    @pokemon_atual.setter
    # Avisa que o pokémon que quer virar atual tem que estár na equipe e gera um erro e interrompe a execução normal do código.
    def pokemon_atual(self, p: Pokemon):
        if p not in self.pokemons:
            raise ValueError("O Pokémon selecionado deve pertencer à equipe.")
        else:
            self.__pokemon_atual = p

    @property
    def inventario(self):
        return self.__inventario

    @property
    def pokemons(self):
        return self.__pokemons

    @property
    def insignias(self):
        return self.__insignias

    @insignias.setter
    def insignias(self, valor: int):
        # Avisa que a quantide de insignias não pode ficar abaixo de 0 e gera um erro e interrompe a execução normal do código.
        if valor < 0:
            raise ValueError("A quantidade de insignias não pode ser negativa.")
        self.__insignias = valor

    # Se o treinador não tiver com o pokémon, o pókemon que ele selecionou é adicionado á lista de pokémons.
    def adicionar_pokemon(self, p: Pokemon):
        # Verifica se tem menos de 6 pokémons na equipe, se não tiver retorna falso.
        if len(self.pokemons) >= 6:
            print("A equipe não pode ter mais de 6 Pokémons.")
            return False

        # Se o pokémon já tiver na equipe o treinador é avisado, se não tiver retorna falso.
        if p in self.pokemons:
            print("Este Pokémon já está na equipe.")
            return False

        # Se o pokémon não tiver na equipe e a equipe for menor que 6 ele é adicionado na equipe.
        self.pokemons.append(p)

        # Se o treinador não tiver nenhum pokémon equipado, o primeiro pokémon que ele adicionar vai virar o atual.
        if self.pokemon_atual is None:
            self.pokemon_atual = p

        return True

    # Se o treinador tiver com o pokémon, o pokémon que ele selecionou é removido da lista de pokémons.
    def remover_pokemon(self, p: Pokemon):
        # Verifica se o treinador tem mais de 1 pokémon para poder remover um pokémon e retorna falso.
        if len(self.pokemons) <= 1:
            print("O treinador não pode ficar com menos de 1 Pokémon.")
            return False

        # Se o pokémon não tiver na equipe o treinador é avisado e retorna falso.
        if p not in self.pokemons:
            print("Você não pode remover esse Pokémon porque você não está com ele!")
            return False
        # Se o pokémon que tem que ser removido for o pokémon atual, o pokémon atual é removido da equipe e se o treinador tiver mais que 1 pokémon, o pokémon atual vira o primeiro pokémon da lista de pokémons.
        if p == self.pokemon_atual:
            self.pokemons.remove(p)
            self.pokemon_atual = self.pokemons[0]
            return True

        # Se o pokémon tiver na equipe e for diferente do pokémon atual ele é apenas removido da equipe.
        self.pokemons.remove(p)
        return True

    # Se o treinador tiver com o pokémon o pókemon que ele selecionou vira o atual.
    def selecionar_pokemon(self, p: Pokemon):
        # Verifica se o pokémon está nocauteado antes de selecionar.
        if p.nocauteado == True:
            print("Você não pode selecionar esse Pokémon porque ele está nocauteado!")
            return False

        # Se o treinador não tiver com o pokémon em sua equipe, o treinador é avisado e retorna falso.
        if p not in self.pokemons:
            print("Você não pode selecionar esse Pokémon porque você não está com ele!")
            return False

        # Se o treinador tiver com o pokémon em sua equipe e ele não estiver nocauteado ele vira o pokémon atual.
        if p in self.pokemons and p.nocauteado == False:
            self.pokemon_atual = p
            return True

    def usar_item(self, item: Item):
        # Se o item não tiver no inventario é avisado.
        if item not in self.inventario:
            print("Este item não está no inventário.")
            return False

        # Verifica e avisa se o item tiver acabau.
        if item.quantidade <= 0:
            print("Este item acabou.")
            return False

        # Verifica e avisa se o treinador não tiver nenhum pokémon equipado no momento.
        if self.pokemon_atual is None:
            print("Nenhum Pokémon está selecionado.")
            return False

        # Usa o item (metodo que vem da interface Item).
        item.usar(self.pokemon_atual)

        # Se o item tiver acabado ele é removido do inventário.
        if item.quantidade == 0:
            self.inventario.remove(item)

        return True


class PocaoDeCura(Item):
    def __init__(self, quantidade: int = 1, cura: int = 20):
        super().__init__("Poção de Cura", quantidade)
        self.__cura = cura

    def usar(self, alvo: Pokemon):
        # Verifica se o pokémon está nocauteado.
        if alvo.nocauteado == True:
            print(f"{alvo.nome} está nocauteado! Use um Reviver.")
            return False
        # Verifica se o pokémon está com a vida cheia.
        if alvo.hp >= alvo.hp_maximo:
            print(f"{alvo.nome} já está com o HP cheio.")
            return False

        hp_antes = alvo.hp  # Variavel que guarda o hp antes da cura.

        # Se o Pokémon tiver com a vida menor que a maxima e não tiver nocauteado ele é curado e é removido o item de cura.
        if alvo.hp < alvo.hp_maximo and alvo.nocauteado == False:
            alvo.hp = alvo.hp + self.__cura  # Usa o setter do hp para curar o pokémon.
            self.quantidade -= 1  # Diminui a quantidade desse item do inventario.
            print(
                f"{alvo.nome} recuperou {alvo.hp - hp_antes} de HP! ({alvo.hp}/{alvo.hp_maximo})"
            )


class Reviver(Item):
    def __init__(self, quantidade: int = 1, porcentagem: float = 0.5):
        super().__init__("Reviver", quantidade)
        self.__porcentagem = porcentagem

    def usar(self, alvo: Pokemon):
        # Verifica se o pokémon está nocauteado.
        if alvo.nocauteado == False:
            print(f"{alvo.nome} não está nocauteado.")
            return False
        else:
            alvo.nocauteado = False  # Altera a condição de nocauteado do pokémon.
            # Usa o setter do hp para devolver 50% do hp do pokémon em um número inteiro.
            alvo.hp = int(alvo.hp_maximo * self.__porcentagem)
            self.quantidade -= 1  # Diminui a quantidade desse item do inventario.
            print(f"{alvo.nome} foi revivido com {alvo.hp}/{alvo.hp_maximo} de HP!")


class Elixir(Item):
    def __init__(self, quantidade: int = 1, pp_restaurado: int = 10):
        super().__init__("Elixir", quantidade)
        self.__pp_restaurado = pp_restaurado

    def usar(self, alvo: Pokemon, habilidade: Habilidade):
        # Verifica se o pokémon está nocauteado.
        if alvo.nocauteado:
            print(f"{alvo.nome} está nocauteado! Use um Reviver.")
            return False

        # Verifica se o pokémon tem essa habilidade.
        if habilidade not in alvo.habilidades:
            print(f"{alvo.nome} não possui essa habilidade.")
            return False

        # Se a habilidade estiver com o PP cheio, o elixir é gasto mesmo assim.
        if habilidade.pp_atual >= habilidade.pp_maximo:
            self.quantidade -= 1
            print(f"{habilidade.nome} já estava com o PP cheio. O elixir foi desperdiçado!")
            return True
        # Se o pp da habilidade for menor que o máximo, o elixir restaura os PP (sem passar do máximo) e diminui o item do inventario.
        elif habilidade.pp_atual < habilidade.pp_maximo:
            habilidade.pp_atual = min(habilidade.pp_maximo, habilidade.pp_atual + self.__pp_restaurado)
            self.quantidade -= 1
            print(f"{habilidade.nome} teve {self.__pp_restaurado} pontos de PP restaurados.")
            return True  # Avisa o usar_item que o item foi usado de fato.
