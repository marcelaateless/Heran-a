# classe pai 
class Animal:
    def __init__(self, nome, idade):
        self.__nome = nome
        self.__idade = idade

    def apresentar(self):
        print("Olá, meu nome é %s e tenho %d anos." % (self.__nome, self.__idade))

    def get_nome(self):
        return self.__nome

    def get_idade(self):
        return self.__idade

    def set_nome(self, novo_nome):
        self.__nome = novo_nome

    def set_idade(self, nova_idade):
        self.__idade = nova_idade


# classes filhas
class Cachorro(Animal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.__raca = raca

    def latir(self):
        print("Au au!")

    def get_raca(self):
        return self.__raca

    def set_raca(self, nova_raca):
        self.__raca = nova_raca


class Gato(Animal):
    def __init__(self, nome, idade, cor):
        super().__init__(nome, idade)
        self.__cor = cor

    def miar(self):
        print("Miaau!")

    def get_cor(self):
        return self.__cor

    def set_cor(self, nova_cor):
        self.__cor = nova_cor


class Lobo(Animal):
    def __init__(self, nome, idade, habitat):
        super().__init__(nome, idade)
        self.__habitat = habitat

    def som(self):
        print("aauuuuuu!")

    def get_habitat(self):
        return self.__habitat

    def set_habitat(self, novo_habitat):
        self.__habitat = novo_habitat


# classe pai
class Selvagens:
    def __init__(self, nome, idade, peso):
        self.__nome = nome
        self.__idade = idade
        self.__peso = peso

    def apresentar(self):
        print("Sou um animal selvagem chamado %s"%self.__nome)

    def rugir(self):
        print("ROOOAAAR!")

    def get_nome(self):
        return self.__nome

    def get_idade(self):
        return self.__idade

    def get_peso(self):
        return self.__peso

    def set_nome(self, nome):
        self.__nome = nome

    def set_idade(self, idade):
        self.__idade = idade

    def set_peso(self, peso):
        self.__peso = peso

# classe filha
class Tigre(Selvagens):
    def __init__(self, nome, idade, peso, habitat):
        super().__init__(nome, idade, peso)
        self.__habitat = habitat

    def cacar(self):
        print("O tigre está caçando!")

    def get_habitat(self):
        return self.__habitat

    def set_habitat(self, habitat):
        self.__habitat = habitat



a = Animal("Max", 8)

c1 = Cachorro("Bolt", 2, "Pastor Alemão")
g1 = Gato("Luna", 1, "Preto")
l1 = Lobo("Nick", 5, "Deserto")
t1 = Tigre("Rajah", 6, 210, "Selva")

a.apresentar()
c1.apresentar()
g1.apresentar()
l1.apresentar()
t1.apresentar()

t1.rugir()
t1.cacar()
c1.latir()
g1.miar()
l1.som()

a.set_nome("Zeus")
print(a.get_nome())

c1.set_idade(3)
print(c1.get_idade())

g1.set_nome("Nina")
print(g1.get_nome())

print(t1.get_nome())
print(t1.get_idade())
print(t1.get_peso())
print(t1.get_habitat())