import random


class Character:
    def __init__(self, name):
        self.name = name
        self.damage = 0
        self.health = 100

    def get_damage(self, damage):
        self.health -= damage
        self.health = 0 if self.health < 0 else self.health
        print(f"{self.name} получает {damage} урона.")
        print(f"Состояние здоровья {self.name}: {self.health}")
        if not self.is_alive():
            print(f"{self.name} погибает.")

    def is_alive(self):
        if self.health > 0:
            return True
        else:
            return False


class Player(Character):
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.stamina = 200
        self.damage = 10
        self.energy_cost = 10

    def attack(self, target):
        if self.is_alive():
            if target.is_alive():
                if self.stamina >= self.energy_cost:
                    print(f"-{self.name} атакует {target.name}!-")
                    target.get_damage(self.damage)
                    self.stamina -= self.energy_cost
                    print(f"Выносливости осталось: {self.stamina}")
                else:
                    print("Нет сил, чтобы драться!")
            else:
                print("Враг уже повержен.")
        else:
            print("Вы умерли. Атаковать нельзя.")
        
    def eat(self, food):
        if food.fresh:
            self.health += food.value
            print(f"{self.name} съедает {food.name}." 
                  f" +{food.value} к здоровью.")
        else:
            self.health -= food.value
            print(f"{self.name} съедает {food.name}. Но эта еда протухла..." 
                  f" -{food.value} от здоровья.")
            
    def rest(self):
        self.stamina = 200
        print("Вы отдыхаете и восстанавливаете свои силы!")

    def take_weapon(self, weapon):
        self.damage += weapon.damage
        self.energy_cost += weapon.weight

class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage
        self.weight = int(0.4 * damage)


class Food:
    def __init__(self, name, value):
        self.name = name
        self.value = value
        if random.random() < 0.3:
            self.fresh = False
        else:
            self.fresh = True


class Enemy(Character):
    def __init__(self, name):
        self.name = name
        self.damage = 15
        self.health = 60
    
    def attack(self, target):
        if self.health > 0:
            print(f"-{self.name} атакует {target.name}!-")
            target.get_damage(self.damage)


class EnemyBoss(Enemy):
    def __init__(self, name):
        super().__init__(name)
        self.health = 200
        self.damage = 20
        self.counter = 0

    def attack(self, target):
        if self.counter < 2:
            super().attack(target)
            self.counter += 1
        else:
            self.__super_attack__(target)
            self.counter = 0

    def __super_attack__(self, target):
        if self.health > 0:
            super_damage = self.damage + self.health * 0.2
            print(f"-Супер атака от {self.name}!-")
            target.get_damage(super_damage)



if __name__ == "__main__":
    character = Player("Уилл Байерс")
    demogorgon = Enemy("Демогоргон")
    vecna = EnemyBoss("Векна")
    weapon = Weapon("Огненный шар", 30)
    character.take_weapon(weapon)
    for _ in range(6):
        character.attack(vecna)
        vecna.attack(character)
        print("")

    