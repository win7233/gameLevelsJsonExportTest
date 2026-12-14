# === IMPORTS & INIT ===
from functools import lru_cache
import json, math, pygame, random
import os

WIDTH, HEIGHT = 1280, 800
# initialization of basic unchanging things
pygame.init()
displaySurface = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()

class Screen:
	def __init__(self, backgroundColour, screenNumber):
		self.screenNumber = screenNumber #make screenNumber an object attribute
		self.backgroundColour = backgroundColour # make backgroundColour an object attr

		# try/except loop to find a background image and use the fallback if if there isn't one
		try:
			self.backgroundImage = pygame.image.load(os.path.join('Assets','Backgrounds',f'{self.screenNumber}'))
		except FileNotFoundError as e:
			print(f"Error: {e}")
			print(f"Clarification: file was not found when trying to load a background image during screen {self.screenNumber} initialization. \nUsing fallback instead")
			self.backgroundImage = pygame.image.load(os.path.join('Assets','Backgrounds','fallBack.jpg'))
		self.backgroundImage = self.backgroundImage.convert() # convert it to a surface bitmap for performance reasons

		self.backgroundColour = backgroundColour

	def drawBackground(self, displaySurface):
		displaySurface.fill(self.backgroundColour)
		try:
			displaySurface.blit(self.backgroundImage)
		except FileNotFoundError as e:
			print(f"Error: {e}")
			print(f"Clarification: file not found when trying to blit the backgroundImage to displaySurface in Level.drawBackground")
	# == dictionary imports and exports ===
	def to_dict(self):
		"""returns all the data of this object as a dictionary"""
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
	def __init__(self):
		self._x = WIDTH/2
		self._y = HEIGHT/2
		self.speed = 8
		self.radius = 12
	# === PROPERTIES===
	@property
	def x(self):
		return self._x
	@property
	def y(self):
		return self._y
	# === SETTERS ===
	@x.setter
	def x(self,other):
		self._x = max(0,min(other,WIDTH))
	@y.setter
	def y(self,other):
		self._y = max(0,min(other,HEIGHT))
	# === OTHER METHODS ===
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

	def draw(self, displaySurface):
		pygame.draw.circle(displaySurface, "red", (self.x, self.y), self.radius)


class Level:
	def __init__(self):
		"""create a list of screens"""
		self._screensList = []
		self.readScreensFromJSON()
		self._currentScreen = self._screensList[0] # make current level variable and set it to the first level in the list
		"""create a player"""
		self.adventurer = Player()

	def update(self):
		# update player position
		self.adventurer.update()
		# update check if player is offscreen and fix if they arent
		if self.adventurer.x == WIDTH:
			self.switchToNextLevel()
		elif self.adventurer.x == 0:
			self.switchToPreviousLevel()
		
		# === Draw Background ===
		self._currentScreen.drawBackground(displaySurface)
		# === Draw everything else ===
		self.adventurer.draw(displaySurface)
		

	def switchToNextLevel(self):
		"""
		checks if there is a next level and switches to it if able. sets the players x to the opposite side
		does nothing if unable
		"""
		i = self._currentScreen.screenNumber +1 # i is the prospective next level number
		if i == self._screensList[-1].screenNumber +1: # if the current level thats about to be selected is the last number just exit
			return
		else:
			self._currentScreen = self._screensList[i]
			self.adventurer.x = 0

	def switchToPreviousLevel(self):
		"""
		checks if there is a previous level and switches to it if able. does nothing if unable
		"""
		i = self._currentScreen.screenNumber -1
		# check if the current level thats about to be selected exists and if it doesn't, just change nothing
		if i == -1:
			return
		else:
			self.adventurer.x = WIDTH -1
			self._currentScreen = self._screensList[i]

	# === JSON read/write handling ===
	def writeScreensToJSON(self):
		"""
		writes the current screens to a JSON file called dump.json
		"""
		screensListCopy = [] # create a temp list
		# iterate through the current screensList
		for i in self._screensList[:]:
			screensListCopy.append(i.to_dict())
		with open("dump.json", mode="w") as file:
			file.write(json.dumps(screensListCopy, indent=4))

	def readScreensFromJSON(self):
		"""
		reads a list from a file called dump.json (that was writen with writeScreensToJSON)
		iterates through the list contained in that file and recreates the json file contained in it
		has checks for json decode and filenotfound errors so the game can continue and just reset the stuff
		"""
		try:
			with open("dump.json", mode="r") as file: 		#<open dump.json
				screensOutList = json.load(file) 		#<read the dump.json file (this list contains dictionaries
			screensReturnsList = [] 				#<will be filled with Screen objects created from the dictionaries in screensOutList
			for i in screensOutList:
				screensReturnsList.append(Screen.from_dict(i))	#<take the dictionaries that are in screensOutList (from the json file) and turn them into Screens
			self._screensList = screensReturnsList

		except FileNotFoundError as missingFileError:
			# self.fallBackRecreateScreensList()
			print(f"Error: {missingFileError} \nClarification: File dump.json not found, starting fresh, closing gracefully")
			exit()

		except json.JSONDecodeError as decodeError:
			# self.fallBackRecreateScreensList()
			print(f"Error: {decodeError} \nClarification: File dump.json was corrupt, closing gracefully")
			exit()

	# fallback just in case something goes wrong in screen loading
	def fallBackRecreateScreensList(self):
		"""
		generates screens fresh
		called if something goes wrong in loading the screens data file
		creates a new screens list and then writes that file to json
		"""
		tempScreensList = []
		for i in range(10):
			currentlyGeneratedScreen = Screen((random.randint(0,255),random.randint(0,255),random.randint(0,255)),i)
			tempScreensList.append(currentlyGeneratedScreen)
		self._screensList = tempScreensList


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
				elif event.key == pygame.K_w:
					world.writeScreensToJSON()
		world.update()
		pygame.display.flip()
	pygame.quit()

main()
