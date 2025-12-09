from treasure import Treasure
from player import Player
from randomNum import Random
import sys
from randomNum import Random
from weapon import Weapons
rand= Random()
if len(sys.argv) > 1:
  rand.setSeed(int(sys.argv[1]))




class Game:
    
    # the constructor (initialize all game variables)
    def __init__(self, w, f, numplayers):  
        self.gameBoardWidth = w
        self.gameBoardHeight = f
        self.listOfPlayers = []
        self.listOfTreasures = []
        self.listofWeapons = []
        self.numplayers = numplayers
        self.indexcounter = 0
        self.bestpoints = 0
        self.extravariable = True
        
        for players in range(self.numplayers):
            self.indexcounter += 1
            newplayer = Player(rand.randrange(self.gameBoardWidth), rand.randrange(self.gameBoardHeight),str(self.indexcounter))
            self.indexcounter = int(self.indexcounter)
            self.listOfPlayers.append(newplayer)
            
        
        
        t1 = Treasure("silver","S", 20, rand.randrange(self.gameBoardWidth), rand.randrange(self.gameBoardHeight))
        self.listOfTreasures.append(t1)
        t2 = Treasure("gold","G", 25, rand.randrange(self.gameBoardWidth), rand.randrange(self.gameBoardHeight))
        self.listOfTreasures.append(t2)
        t3 = Treasure("platinum", "P", 50, rand.randrange(self.gameBoardWidth), rand.randrange(self.gameBoardHeight))
        self.listOfTreasures.append(t3)
        t5 = Treasure("diamond", "D", 40, rand.randrange(self.gameBoardWidth), rand.randrange(self.gameBoardHeight))
        t4 = Treasure("emerald", "E", 35, rand.randrange(self.gameBoardWidth), rand.randrange(self.gameBoardHeight))
        self.listOfTreasures.append(t5)
        self.listOfTreasures.append(t4)
        w1 = Weapons("gun", "/", rand.randrange(self.gameBoardWidth), rand.randrange(self.gameBoardHeight) ,7)
        self.listofWeapons.append(w1)
        w2 = Weapons("grenade", "o", rand.randrange(self.gameBoardWidth), rand.randrange(self.gameBoardHeight), 4 )
        self.listofWeapons.append(w2)
    
    def play(self):
        self.printInstructions()
      
        self.drawUpdatedGameBoard()
    
    
        # MAIN GAME LOOP to ask players what they want to do
        currentPlayerNum = 0
        while (len(self.listOfTreasures) >= 1) and (len(self.listOfPlayers) > 1):
            
            # get the player object for the player whose turn it is
            currentPlayer = self.listOfPlayers[currentPlayerNum];
         
            # ask the player what they would like to do
            choice = input("Player " + currentPlayer.gameBoardSymbol + ", do you want to (m)ove or (r)est? ")
            self.processPlayerInput(currentPlayer, choice)
            
            # show the updated player information and game board
            self.printUpdatedPlayerInformation()
            self.drawUpdatedGameBoard()
            
            # update whose turn it is
            currentPlayerNum += 1
            if currentPlayerNum >= len(self.listOfPlayers):
                currentPlayerNum = 0
            for players in self.listOfPlayers:
                points = players.getPoints()
                if points > self.bestpoints:
                    self.bestpoints = points
                    
        for playersagain in self.listOfPlayers:
            if playersagain.getPoints() == self.bestpoints and len(self.listOfPlayers) > 1:
                print(f"Player {playersagain.gameBoardSymbol} wins!")
        for playersagain1 in self.listOfPlayers:
            if len(self.listOfPlayers) < 2:
                print(f"Player {playersagain1.gameBoardSymbol} wins!")
            
            

        
     
 
        
        
    
    
    def processPlayerInput(self, plyr, action):
        if action == "m":  # move
            
            direction = input("Which direction (r, l, u, or d)? ")
            distance = int(input("How Far? "))
                
                

            if plyr.energy - (distance* .5) < 0:
                farthestdistance = plyr.energy * 2.0
                plyr.move(direction, farthestdistance)
                plyr.energy = 0.0
            else:
                plyr.move(direction,distance)
                plyr.energy = plyr.energy - (distance * .5)
            for players in self.listOfPlayers:
                if plyr.x == players.x and plyr.y == players.y and players.gameBoardSymbol != plyr.gameBoardSymbol:
                    print(f"You eliminated player {players.gameBoardSymbol} from the game!")
                    self.listOfPlayers.remove(players)


            for weapons in self.listofWeapons:
                if plyr.x == weapons.xyy and plyr.y == weapons.yyy:
                    plyr.collectWeapon(weapons)
                    print(f"You acquired the {weapons.name}!")
                    self.listofWeapons.remove(weapons)
                break
            


        elif action == "a":
            
            bestweapon = plyr.collectedWeapons[0]
            for weapons in plyr.collectedWeapons:
                
                if weapons.strikingdistance > bestweapon.strikingdistance:
                    bestweapon = weapons


            
            
            
            arealethalaroundplyr1 = plyr.x + bestweapon.strikingdistance
            arealethalaroundplyr2 = plyr.x - bestweapon.strikingdistance
            arealethalaroundplyr3 = plyr.y + bestweapon.strikingdistance
            arealethalaroundplyr4 = plyr.y - bestweapon.strikingdistance

            for players in self.listOfPlayers:
                    if players != plyr and players.x <= arealethalaroundplyr1 and players.x >= arealethalaroundplyr2 and players.y <= arealethalaroundplyr3 and players.y >= arealethalaroundplyr4:
                        print(f"You eliminated player {players.gameBoardSymbol} from the game!")
                        self.listOfPlayers.remove(players)
                    #elif players != plyr and players.y <= arealethalaroundplyr3 and players.y >= arealethalaroundplyr4:
                        #print(f"You elimated player {players.gameBoardSymbol}")
                        #self.listOfPlayers.remove(players)


             




            
        elif action == "rest" or action == "r":
            plyr.energy = plyr.energy + 4.0
        else:
            print("Sorry, that is not a valid choice")

            
                

                
            # check to see if player moved to the location of another game item
        for treasure in self.listOfTreasures:
            if plyr.x == treasure.x and plyr.y == treasure.y:
                plyr.collectTreasure(treasure)
                print("You collected",treasure.name,"worth",treasure.pointValue,"points!")
                self.listOfTreasures.remove(treasure)  # remove the treasure from the list of available treasures
                break

        for weapons in self.listofWeapons:
            if plyr.x == weapons.xyy and plyr.y == weapons.yyy:
                plyr.collectWeapon(weapons)
                print(f"You acquired the {weapons.name}!")
                self.listofWeapons.remove(weapons)
                break
            
       
    
    
    def printUpdatedPlayerInformation(self):
        for p in self.listOfPlayers:
            print("Player " + p.gameBoardSymbol + " has " + str(p.getPoints()) + " points and has " + str(p.energy) + " energy")
      
    
    def drawUpdatedGameBoard(self) :     
        # loop through each game board space and either print the gameboard symbol
        # for what is located there or print a dot to represent nothing is there
        for y in range(0,self.gameBoardHeight):
            for x in range(0,self.gameBoardWidth):
                symbolToPrint = "."
                for treasure in self.listOfTreasures:
                   if treasure.x == x and treasure.y == y:
                      symbolToPrint = treasure.gameBoardSymbol
                for player in self.listOfPlayers:
                   if player.x == x and player.y == y:
                      symbolToPrint = player.gameBoardSymbol
                for weapon in self.listofWeapons:
                    if weapon.xyy == x and weapon.yyy == y:
                        symbolToPrint = weapon.gameBoardSymbol
                print(symbolToPrint,end="")
            print() # go to next row
        print()
       
  
    def printInstructions(self) :
        print("Players move around the game board collecting treasures worth points")
        print("The game ends when all treasures have been collected or only 1 player is left")
        print("Here are the point values of all of the treasures:")
        for treasure in self.listOfTreasures :
            print( "   " + treasure.name + "(" + treasure.gameBoardSymbol + ") " + str(treasure.pointValue) )
        print()

