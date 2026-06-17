import random
import uuid


class SnakeLadder:
    def __init__(self, numberOfPlayers):
        self.ladder = {2: 23, 6: 45, 20: 59, 57: 96, 52: 72, 71: 92}
        self.snake = {50: 5, 43: 17, 56: 8, 73: 15, 84: 58, 87: 49, 98: 40}
        self.numberOfPlayers = numberOfPlayers
        self.playersID = list()
        self.playersInGame = dict()
        self.gameLog = dict()
        self.currentPlayer = ''
        self.userCommands = {'r': 'rolled', 'e': 'exit'}

    def _getPlayerID(self):
        for number in range(self.numberOfPlayers):
            playerID = str(uuid.uuid4()).replace('-', '')
            self.playersID.append(playerID)

    def _getPlayerNames(self):
        for player in self.playersID:
            playerName = input(f"Player {player} name : ")
            self.playersInGame[player] = playerName.capitalize()

    def _makeLogEntry(self):
        if (self.currentPlayer not in self.gameLog):
            self.gameLog[self.currentPlayer] = [[0, 0]]

    def _changeCurrentPlayer(self):
        currentPlayerIndex = self.playersID.index(self.currentPlayer)
        if (currentPlayerIndex == (len(self.playersID)-1)):
            self.currentPlayer = self.playersID[0]
        else:
            self.currentPlayer = self.playersID[currentPlayerIndex+1]

    def currentPlayersMove(self):
        rolledNumber = random.randint(1, 6)
        prevPosition = self.gameLog[self.currentPlayer][-1][-1]
        currentPosition = prevPosition+rolledNumber
        logEntry = [prevPosition, currentPosition]
        self.gameLog[self.currentPlayer].append(logEntry)
        print(f"Got {rolledNumber}, moved {prevPosition} to {currentPosition}\n")

        if (currentPosition in self.ladder or currentPosition in self.snake):
            prevPosition = self.gameLog[self.currentPlayer][-1][-1]
            if (currentPosition in self.ladder):
                currentPosition = self.ladder[currentPosition]
                message = f"Congrats {self.playersInGame[self.currentPlayer]}, You have moved to {currentPosition}\n"

            if (currentPosition in self.snake):
                currentPosition = self.snake[currentPosition]
                message = f"Oops {self.playersInGame[self.currentPlayer]}, You have downgraded to {currentPosition}\n"

            logEntry = [prevPosition, currentPosition]

            self.gameLog[self.currentPlayer].append(logEntry)
            print(message)

        if (currentPosition >= 100):
            return 1
        else:
            return 0

    def _beginGame(self):
        self.currentPlayer = self.playersID[0]
        print("Game is going to start, press r to roll the dice or e to exit the game\n")
        while (True):
            self._makeLogEntry()
            currentRollerMessage = f"{self.currentPlayer} - {self.playersInGame[self.currentPlayer]} : "
            roll = input(currentRollerMessage).lower()

            if (roll not in self.userCommands):
                print("Sorry invalid command found")
                continue

            if (self.userCommands[roll] == 'exit'):
                termMessage = f'Game terminate, Players moves : {self.gameLog}'
                print(termMessage)
                break

            if (self.userCommands[roll] == 'rolled'):
                userMoved = self.currentPlayersMove()
                if (userMoved == 0):
                    self._changeCurrentPlayer()
                    continue

                if (userMoved == 1):
                    wonMessage = f'Hurray {self.playersInGame[self.currentPlayer]}, You won.'
                    print(wonMessage)
                    print(f"Your moves : {self.gameLog[self.currentPlayer]}")
                    break

    def gameHandler(self):
        self._getPlayerID()
        self._getPlayerNames()
        self._beginGame()


numberOfPlayers = 3
game = SnakeLadder(numberOfPlayers)
game.gameHandler()
