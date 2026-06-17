import uuid 
import random
import json


class RockScissors:
    def __init__(self, gameResultElements):
        self._numberOfPlayers = 2
        self.gameResultElements = gameResultElements
        self._playersID = list()
        self._playersInGame = dict()
        self._playerMoves = dict()
        self._userCommands = {'S': 'rolled', 'E': 'exit'}

    def _getPlayerID(self):
        for number in range(self._numberOfPlayers):
            playerID = str(uuid.uuid4()).replace('-', '')
            self._playersID.append(playerID)

    def _getPlayerNames(self):
        for player in self._playersID:
            playerPronounce = self._playersID.index(player)+1
            playerName = input(f"Player {playerPronounce} name : ").strip()
            self._playersInGame[player] = playerName.capitalize()

    def _loadGameComponents(self):
        try:
            with open(file=self.gameResultElements, mode='r') as elements:
                self._gameElements = json.load(elements)
        except:
            print("Could not load the game elements")
            exit(1)

    def _getSelectedMove(self):
        for player in self._playersInGame.keys():
            gameElementsList = list(self._gameElements.keys())
            self._playerMoves[player] = random.choice(gameElementsList)

    def _concludeResult(self):
        playerFirstMove = self._playerMoves[self._playersID[0]]
        playerFirstMoveDetails = self._gameElements[playerFirstMove]
        message = f"{self._playersInGame[self._playersID[0]]} chose : {playerFirstMoveDetails['pronounce']}"
        print(message)

        playerSecondMove = self._playerMoves[self._playersID[1]]
        playerSecondMoveDetails = self._gameElements[playerSecondMove]
        message = f"{self._playersInGame[self._playersID[1]]} chose : {playerSecondMoveDetails['pronounce']}"
        print(message)

        finalConclusion = playerFirstMoveDetails['result'][playerSecondMove]
        finalConclusion = finalConclusion.replace(
            "You", self._playersInGame[self._playersID[0]])
        finalConclusion = finalConclusion.replace(
            "Opponent", self._playersInGame[self._playersID[1]])
        print(f"{finalConclusion}\n")

    def _beginGame(self):
        print("Game is going to start, press s to conclude the outcome or e to exit\n")
        while (True):
            getInput = f"Hello Players {self._playersInGame[self._playersID[0]]} and {self._playersInGame[self._playersID[1]]}, Pres key : "
            givenInput = input(getInput).upper().strip()
            if (givenInput not in self._userCommands):
                print("Sorry invalid command found")
                continue

            if (self._userCommands[givenInput] == 'exit'):
                print(f'Game terminated, Have a good day.')
                break

            self._getSelectedMove()
            self._concludeResult()

    def gameHandler(self):
        self._getPlayerID()
        self._getPlayerNames()
        self._loadGameComponents()
        self._beginGame()


gameResult = 'game-elements.json'
game = RockScissors(gameResult)
game.gameHandler()
