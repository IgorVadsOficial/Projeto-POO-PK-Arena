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
    def usar(self, alvo: Pokemon, habilidade: Habilidade = None):
        pass
    
class PocaoDeCura(Item):
    def __init__(self, quantidade: int = 1, cura: int = 20):
        super().__init__("Poção de Cura", quantidade)
        self.__cura = cura

    def usar(self, alvo: Pokemon, habilidade: Habilidade = None):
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
            print(f"{alvo.nome} recuperou {alvo.hp - hp_antes} de HP! ({alvo.hp}/{alvo.hp_maximo})")
            # Informa ao treinador que o item foi aplicado, para confirmar o uso e remover a unidade se acabou.
            return True


class Reviver(Item):
    def __init__(self, quantidade: int = 1, porcentagem: float = 0.5):
        super().__init__("Reviver", quantidade)
        self.__porcentagem = porcentagem

    def usar(self, alvo: Pokemon, habilidade: Habilidade = None):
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
            # Informa ao treinador que o item foi aplicado, para confirmar o uso e remover a unidade que acabou.
            return True


class Elixir(Item):
    def __init__(self, quantidade: int = 1, pp_restaurado: int = 10):
        super().__init__("Elixir", quantidade)
        self.__pp_restaurado = pp_restaurado

    def usar(self, alvo: Pokemon, habilidade: Habilidade = None):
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