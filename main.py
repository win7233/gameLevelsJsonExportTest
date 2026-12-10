from functools import lru_cache
import json, math, pygame

WIDTH, HEIGHT = 1280, 800

class Level:
    def __init__(self, backgroundColour):
        self.backgroundColour =backgroundColour 
    def drawBackground(self, screen):
        screen.fill(self.backgroundColour)
        pygame.display.flip()
    def to_dict(self):
        dict = {
            "levelNumber" : self.levelNumber,
            "backgroundColour" : self.backgroundColour,
        }
    @classmethod
    def from_dict(cls, data):
        return cls(data["levelNumber"], data["backgroundColour"])

class Level1(Level):
    def __init__(self):
        super().__init__("green")
    def drawBackground(self, screen):
        screen.fill(self.backgroundColour)
        pygame.draw.circle(screen, "red", (200,200), 6)
        pygame.display.flip()

class Player:
    def __init__(self):
        self._x = WIDTH/2
        self._y = HEIGHT/2
        self.speed = 5
        self.radius = 12
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self._x += self.speed
        if keys[pygame.K_RIGHT]:
            self._x += self.speed
    def draw(self, screen):
        pygame.draw.circle(screen, "red", (self._x, self._y), self.radius)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH,HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None,28)
    running = True
    level1 = True
    while running:
        dt = clock.tick(60)/1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        if pygame.key.get_pressed()[pygame.K_SPACE]:
            currentLevel = Level1()
        else:
            currentLevel = Level("blue")
        currentLevel.drawBackground(screen)
    pygame.quit()

main()