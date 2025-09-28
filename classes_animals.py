class Snake:

    def __init__(self):
        self.name = 'Ekans'
        self.nickname = 'Ekans'
        self.cry = '*Hisss*'

    def speak(self):
        print(self.cry)

snake = Snake()
snake.speak()
