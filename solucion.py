from typing import List
from collections import deque
import random

# ==========================================
# Clases de Dominio
# ==========================================
class Player:
    def __init__(self, name: str):
        self.name = name
        self.position = 1
        self.coins = 0
        self.in_penalty_box = False

    def add_coin(self):
        self.coins += 1

    def __str__(self):
        return self.name


class QuestionDeck:
    def __init__(self):
        self.questions_by_category = {
            "Pop": deque(),
            "Science": deque(),
            "Sports": deque(),
            "Rock": deque(),
            "Geography": deque()
        }
        
        for i in range(50):
            self.questions_by_category["Pop"].append(f"Pop Question {i}")
            self.questions_by_category["Science"].append(f"Science Question {i}")
            self.questions_by_category["Sports"].append(f"Sports Question {i}")
            self.questions_by_category["Rock"].append(f"Rock Question {i}")
            self.questions_by_category["Geography"].append(f"Geography Question {i}")

    def next_question(self, category: str) -> str:
        return self.questions_by_category[category].popleft()

# ==========================================
# Motor del Juego
# ==========================================
class Game:
    BOARD_SIZE = 12
    WINNING_COINS = 6

    def __init__(self):
        self.players: List[Player] = []
        self.deck = QuestionDeck()
        self.current_player_index = 0
        self.is_getting_out_of_penalty_box = False

    def add(self, player_name: str) -> bool:
        self.players.append(Player(player_name))
        print(f"{player_name} was added")
        print(f"They are player number {len(self.players)}")
        return True

    def how_many_players(self) -> int:
        return len(self.players)

    def has_enough_players(self) -> bool:
        return self.how_many_players() >= 2

    def roll(self, roll: int):
        player = self.players[self.current_player_index]
        print(f"{player} is the current player")
        print(f"They have rolled a {roll}")

        if player.in_penalty_box:
            self._handle_penalty_box_turn(player, roll)
        else:
            self._handle_normal_turn(player, roll)

    def _handle_penalty_box_turn(self, player: Player, roll: int):
        if roll % 2 != 0:
            self.is_getting_out_of_penalty_box = True
            print(f"{player} is getting out of the penalty box")
            self._move_player(player, roll)
            self._ask_question()
        else:
            print(f"{player} is not getting out of the penalty box")
            self.is_getting_out_of_penalty_box = False

    def _handle_normal_turn(self, player: Player, roll: int):
        self._move_player(player, roll)
        self._ask_question()

    def _move_player(self, player: Player, roll: int):
        new_position = player.position + roll
        if new_position > self.BOARD_SIZE:
            new_position -= self.BOARD_SIZE
        player.position = new_position
        print(f"{player}'s new location is {player.position}")
        print(f"The category is {self._current_category()}")

    def _ask_question(self):
        print(self.deck.next_question(self._current_category()))

    def _current_category(self) -> str:
        player = self.players[self.current_player_index]
        index = (player.position - 1) % 5
        if index == 0:
            return "Pop"
        if index == 1:
            return "Science"
        if index == 2:
            return "Sports"
        if index == 3:
            return "Rock"
        return "Geography"

    def handle_correct_answer(self) -> bool:
        player = self.players[self.current_player_index]
        if player.in_penalty_box:
            if self.is_getting_out_of_penalty_box:
                print("Answer was correct!!!!")
                player.add_coin()
                print(f"{player} now has {player.coins} Gold Coins.")
                
                winner = self._did_player_win()
                player.in_penalty_box = False  # BUG FIX
                self._next_player()
                return winner
            else:
                self._next_player()
                return True
        else:
            print("Answer was correct!!!!")
            player.add_coin()
            print(f"{player} now has {player.coins} Gold Coins.")
            
            winner = self._did_player_win()
            self._next_player()
            return winner

    def wrong_answer(self) -> bool:
        player = self.players[self.current_player_index]
        print("Question was incorrectly answered")
        print(f"{player} was sent to the penalty box")
        player.in_penalty_box = True
        
        self._next_player()
        return True

    def _next_player(self):
        self.current_player_index += 1
        if self.current_player_index == len(self.players):
            self.current_player_index = 0

    def _did_player_win(self) -> bool:
        player = self.players[self.current_player_index]
        return not (player.coins == self.WINNING_COINS)

# ==========================================
# Simulación / Ejecución Manual
# ==========================================
if __name__ == '__main__':
    game = Game()
    
    game.add("Chet")
    game.add("Pat")
    game.add("Sue")

    not_a_winner = True
    
    while not_a_winner:
        game.roll(random.randint(1, 5) + 1)
        
        if random.randint(0, 9) == 7:
            not_a_winner = game.wrong_answer()
        else:
            not_a_winner = game.handle_correct_answer()