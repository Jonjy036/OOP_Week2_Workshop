class Snake:

    def __init__(self):
        self.name = 'Ekans'
        self.nickname = 'Ekans'
        self.cry = '*Hisss*'

    def speak(self):
        print(self.cry)

    def coil(self):
        print(f'{self.name} coils up its own body.')


class Cat:

    def __init__(self):
        self.name = 'Pat'
        self.nickname = 'Postie'
        self.cry = '*Meow*'

    def speak(self):
        print(self.cry)

    def explore(self, location):
        explored_locations = []
        print(f'Exploring {location}')
        explored_locations.append(location)


class Sheep:
    def __init__(self):
        self.name = 'Shaun'
        self.nickname = 'Fluffy'
        self.cry = '*Baaa*'
        self.min_hunger = 0
        self.max_hunger = 100
        self.hunger = 30

    def speak(self):
        print(self.cry)

    def eat(self, sustenance):
        if sustenance <= 0:
            print('I cannot eat this non-nutritious meal')
        elif sustenance > self.hunger:
            print('That is too much food to consume')
        else:
            self.hunger -= sustenance
            print(self.hunger)

class Mouse:
    def __init__(self):
        self.name = 'Mickey'
        self.nickname = 'Danger'
        self.cry = '*Squeek*'
        self.has_cheese = False

    def speak(self):
        print(self.cry)

    def collect_cheese(self):
        self.has_cheese = True
        print(f'{self.nickname} collected a piece of cheese.')

    def deposit_cheese(self):
        self.has_cheese = False
        print(f'{self.nickname} stored the cheese.')


class Cow:
    def __init__(self):
        self.name = 'Daisy'
        self.nickname = 'Spot'
        self.cry = '*Mooo*'
        self.milk = 0

    def speak(self):
        print(self.cry)

    def milk_cow(self):
        self.milk = 0
        print('What a relief.')

    def produce_milk(self):
        self.milk += 10
        print(f'I have produced {self.milk} milk.')
        if self.milk == 30:
            self.milk_cow()

