from functools import lru_cache
import json, math, pygame


class Level:
    def __init__(self, levelNumber):
        self.levelNumber = levelNumber
        self.backgroundColour = "blue"
    def drawBackground(self, screen):
        screen.fill(self.backgroundColour)
