from functools import lru_cache
import json, math, pygame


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
