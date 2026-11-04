class Pokemon:
    def __init__(self, species: str, type: str) -> None:
        self.species = species
        self.type = type

    def execute_attack(self) -> None:
        print(f"{self.species} attacked! ")




charmander = Pokemon("charmander", "Fire")
print(charmander.type)
charmander.execute_attack()
