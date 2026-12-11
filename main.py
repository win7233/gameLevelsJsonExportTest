from functools import lru_cache
import json, math, pygame, random
import os

WIDTH, HEIGHT = 1280, 800

class Level:
	def __init__(self, backgroundColour, levelNumber):
		self.levelNumber = levelNumber
		try:
			self.backgroundImage = pygame.image.load(os.path.join('Assets','Backgrounds',f'{self.levelNumber}'))
		except FileNotFoundError as e:
			print(f"Error: {e}")
			print("Clarification: file was not found when trying to load a background image during level initialization")
		self.backgroundColour = backgroundColour
	def drawBackground(self, screen):
		screen.fill(self.backgroundColour)
		try:
			screen.blit(self.backgroundImage,(0,0))
		except FileNotFoundError as e:
			print(f"Error: {e}")
			print(f"Clarification: file not found when trying to blit the backgroundImage to screen in Level.drawBackground")
	def to_dict(self):
		return {
			"levelNumber" : self.levelNumber,
			"backgroundColour" : self.backgroundColour,
		}
	@classmethod
	def from_dict(cls, data):
		# takes data from a given dictionary (data) and returns a level object matching the one that generated data
		backgroundColour = data["backgroundColour"]
		levelNumber = data["levelNumber"]
		return cls(backgroundColour, levelNumber)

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
		pygame.draw.circle(screen, "red", {self._x, self._y}, self.radius)

def genLevels(n):
	levels = []
	for i in range(n):
		currentlevel = Level((random.randint(0,255),random.randint(0,255),random.randint(0,255)),i)
		levels.append(currentlevel)
	return levels

def main():
	pygame.init()
	screen = pygame.display.set_mode((WIDTH,HEIGHT))
	clock = pygame.time.Clock()
	running = True
	won = False
	level1 = True
	levelsList = genLevels(2) # generate list of levels
	currentLevel = levelsList[0] # make current level the first level in the list
	while running and not won:
		dt = clock.tick(60)/1000
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				running = False
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_2:
					i = currentLevel.levelNumber +1
					if i == levelsList[-1].levelNumber: # if the current level thats about to be selected is the last number just win
						"""not perfect because the last level wont be played but works for my proof of concept"""
						won = True
						print("you won")
						exit
					currentLevel = levelsList[i]
		currentLevel.drawBackground(screen)
		pygame.display.flip()
	pygame.quit()

main()
