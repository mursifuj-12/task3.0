class GachaGame:
    genre = "Gacha"
    platform = "Mobile"

    def __init__(self, name: str, year: int, characters: list, rarity: str, element: str):
        # атрибуты объекта
        self.name = name
        self.year = year
        self.characters = characters
        self.rarity = rarity
        self.element = element

    def __str__(self):
        chars = ", ".join(self.characters)
        return f"{self.name} ({self.year}) ,\nПерсонажи: {chars} , {self.rarity} , {self.element}"

    def add_character(self, new_char: str):
        """ добавить персонажа"""
        self.characters.append(new_char)
        print(f" {new_char} добавлен в {self.name}")

    def remove_character(self, old_char: str):
        """ удалить персонажа"""
        if old_char in self.characters:
            self.characters.remove(old_char)
            print(f" {old_char} удален из {self.name}")
        else:
            print(f" {old_char} не найден")

    def change_rarity(self, new_rarity: str):
        """изменить редкость"""
        self.rarity = new_rarity
        print(f" Редкость изменена на {new_rarity}")

    def game_age(self, current_year: int):
        """ узнать возраст игры"""
        age = current_year - self.year
        print(f" Игре {age} лет")
        return age

print()
print("создаём игры")
print()

game1 = GachaGame("Honkai: Star Rail", 2023, ["Бутхилл", "Аргенти"], "5 звезд", "Физический")
game2 = GachaGame("Arknights", 2019, ["Эбенхольц", "Серебро"], "6 звезд", "Артс")
game3 = GachaGame("Genshin Impact", 2020, ["Нёвиллет", "Е Лань"], "4 звезд", "Гидро")

print("игры созданы!!! ура!!!")

# информация
print("информация об играх:")
print()
print(game1)
print(game2)
print(game3)

print()
# методы на game1
game1.add_character("Яо Гуан")
game1.remove_character("Аргенти")

# на game2
game2.add_character("Люмен")
game2.remove_character("Серебро")
game2.game_age(2026)

#на game3
game3.change_rarity("5 звезд")
game3.game_age(2025)

print()

print(f"{game1}")
print(f"{game2}")
print(f"{game3}")