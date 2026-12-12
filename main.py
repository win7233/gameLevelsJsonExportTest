from functools import lru_cache
import json, math, pygame, random
import os

WIDTH, HEIGHT = 1280, 800

class Screen:
	def __init__(self, backgroundColour, screenNumber):
		self.screenNumber = screenNumber #make screenNumber an object attribute

		# try/except loop to find a background image and use the fallback if if there isn't one
		try:
			self.backgroundImage = pygame.image.load(os.path.join('Assets','Backgrounds',f'{self.screenNumber}'))
		except FileNotFoundError as e:
			print(f"Error: {e}")
			print(f"Clarification: file was not found when trying to load a background image during level {self.screenNumber} initialization. \nUsing fallback instead")
			self.backgroundImage = pygame.image.load(os.path.join('Assets','Backgrounds','fallBack.jpg'))
		self.backgroundImage = self.backgroundImage.convert() # convert it to a surface bitmap for performance reasons

		self.backgroundColour = backgroundColour
	def drawBackground(self, displaySurface):
		displaySurface.fill(self.backgroundColour)
		try:
			displaySurface.blit(self.backgroundImage,(0,0))
		except FileNotFoundError as e:
			print(f"Error: {e}")
			print(f"Clarification: file not found when trying to blit the backgroundImage to displaySurface in Level.drawBackground")
	def to_dict(self):
		"""returns all the data of the file as a dictionary"""
		return {
			"screenNumber" : self.screenNumber,
			"backgroundColour" : self.backgroundColour,
		}
	@classmethod
	def from_dict(cls, data):
		"""takes data from a given dictionary (data) and returns a level object matching the one that generated data"""
		backgroundColour = data["backgroundColour"]
		screenNumber = data["screenNumber"]
		return cls(backgroundColour, screenNumber)

class Player:
	def __init__(self, currentLevel):
		self.x = WIDTH/2
		self.y = HEIGHT/2
		self.speed = 5
		self.radius = 12
		self.currentLevel = currentLevel
	def update(self):
		global currentLevel
		keys = pygame.key.get_pressed()
		# move left/right
		if keys[pygame.K_LEFT]:
			self.x -= self.speed
		if keys[pygame.K_RIGHT]:
			self.x += self.speed
		# move up/down
		if keys[pygame.K_UP]:
			self.y -= self.speed
		if keys[pygame.K_DOWN]:
			self.y += self.speed
		self.x = max(0, min(self.x,WIDTH))
		self.y = max(0, min(self.y,HEIGHT))

	def draw(self, displaySurface):
		pygame.draw.circle(displaySurface, "red", (self.x, self.y), self.radius)


class Level:
	def __init__(self):
		"""create a list of screens"""
		self._screensList = []
		for i in range(10):
			currentlyGeneratedScreen = Screen((random.randint(0,255),random.randint(0,255),random.randint(0,255)),i)
			self._screensList.append(currentlyGeneratedScreen)
		self._currentScreen = self._screensList[0] # make current level variable and set it to the first level in the list
		"""create a player"""
		self.adventurer = Player(self)

	def update(self):
		# update player position
		self.adventurer.update()
		# update check if player is offscreen and fix if they arent
		if self.adventurer.x == WIDTH:
			self.adventurer.x = 0
			self.switchToNextLevel()
		elif self.adventurer.x == 0:
			self.adventurer.x = WIDTH
			self.switchToPreviousLevel()
		
		self._currentScreen.drawBackground(displaySurface)
		self.adventurer.draw(displaySurface)
		

	def switchToNextLevel(self):
		"""
		checks if there is a next level and switches to it if able. does nothing if unable
		"""
		i = self._currentScreen.screenNumber +1 # i is the prospective next level number
		if i == self._screensList[-1].screenNumber +1: # if the current level thats about to be selected is the last number just exit
			return
		self._currentScreen = self._screensList[i]
		self.adventurer._x = 0

	def switchToPreviousLevel(self):
		"""
		checks if there is a previous level and switches to it if able. does nothing if unable
		"""
		i = self._currentScreen.screenNumber -1
		# check if the current level thats about to be selected exists and if it doesn't, just change nothing
		if i == -1:
			return
		self._currentScreen = self._screensList[i]
		self.adventurer._y = WIDTH

pygame.init()
displaySurface = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()

def main():
	world = Level()
	running = True
	won = False
	while running and not won:
		dt = clock.tick(60)/1000
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				running = False
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_q:
					running = False
		world.update()
		pygame.display.flip()
	pygame.quit()

main()
