from functools import lru_cache
import json, math, pygame

WIDTH, HEIGHT = 1280, 800

class Level:
    def __init__(self, levelNumber, backgroundColour):
        self.levelNumber = levelNumber
        self.backgroundColour =backgroundColour 
    def drawBackground(self, screen):
        screen.fill(self.backgroundColour)
    def to_dict(self):
        dict = {
            "levelNumber" : self.levelNumber,
            "backgroundColour" : self.backgroundColour,
        }
    @classmethod
    def from_dict(cls, data):
        return cls(data["levelNumber"], data["backgroundColour"])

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
