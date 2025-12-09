
class Player :

    # the constructor (initialize all Player variables)
    def __init__(self, initialX, initialY, symb) :     
        self.x = initialX
        self.y = initialY
        self.energy = 8
        self.collectedTreasures = []
        self.gameBoardSymbol = symb
        self.collectedWeapons = []

    
    def getPoints(self):
        totalPoints = 0
        for item in self.collectedTreasures:
            totalPoints += item.pointValue
        return totalPoints
    
    
    def collectTreasure(self, treasureItem) :
        self.collectedTreasures.append(treasureItem)


    def collectWeapon(self, weaponItem):
        self.collectedWeapons.append(weaponItem)
    
    
    def move(self, direction, distanceToMove):
        if direction == "r":
            self.x = self.x + distanceToMove
        elif direction == "l":
            self.x = self.x - distanceToMove
        elif direction == "u":
            self.y = self.y - distanceToMove          
        elif direction == "d":
            self.y = self.y + distanceToMove  
        else:
            print("That is not a valid direction")
        
        
        
