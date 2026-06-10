from direct.showbase.ShowBase import ShowBase
from direct.gui.OnscreenText import OnscreenText
from direct.gui.DirectGui import DirectEntry
from panda3d.core import WindowProperties
import random

class HangmanGame(ShowBase):

    def __init__(self):
        ShowBase.__init__(self)

        props = WindowProperties()
        props.setTitle("Hangman Game")
        self.win.requestProperties(props)

        self.setBackgroundColor(0.2, 0.6, 1.0)

        self.words = [
            "apple", "robot", "music", "house", "python",
            "engineer", "network", "signal", "voltage",
            "computer", "battery", "circuit", "random"
        ]

        self.game_over = False
        self.setup_game()

        self.entry = DirectEntry(
            text="",
            scale=0.07,
            width=2,
            numLines=1,
            command=self.check_guess,
            pos=(-0.2, 0, -0.25)
        )

        self.entry.setFocus()

    def setup_game(self):
        self.word = random.choice(self.words)

        self.guessed_word = ["_"] * len(self.word)
        self.guessed_letters = []
        self.wrong_guesses = 0
        self.max_wrong = 6
        self.game_over = False

        self.hint_text = OnscreenText(
            text=f"Hint: starts with '{self.word[0]}'",
            pos=(0, 0.55),
            scale=0.07,
            fg=(1, 1, 0, 1)
        )

        self.title = OnscreenText(
            text="HANGMAN GAME",
            pos=(0, 0.85),
            scale=0.12,
            fg=(1, 1, 0, 1)
        )

        self.word_text = OnscreenText(
            text=" ".join(self.guessed_word),
            pos=(0, 0.4),
            scale=0.1
        )

        self.status_text = OnscreenText(
            text="Wrong guesses left: 6",
            pos=(0, 0.15),
            scale=0.07,
            fg=(0, 1, 0, 1)
        )

        self.used_text = OnscreenText(
            text="Used: ",
            pos=(0, -0.45),
            scale=0.05
        )

    def restart_game(self):
        self.hint_text.destroy()
        self.word_text.destroy()
        self.status_text.destroy()
        self.used_text.destroy()

        self.setup_game()

    def check_guess(self, guess):

        # =========================
        # RESTART LOGIC (ENTER)
        # =========================
        if self.game_over:
            self.restart_game()
            self.entry.enterText("")
            self.entry.setFocus()
            return

        guess = guess.lower().strip()

        # clear input every time
        self.entry.enterText("")
        self.entry.setFocus()

        if len(guess) != 1 or not guess.isalpha():
            self.status_text.setText("Enter one letter only!")
            return

        if guess in self.guessed_letters:
            self.status_text.setText("Letter already used!")
            return

        self.guessed_letters.append(guess)
        self.used_text.setText("Used: " + ", ".join(self.guessed_letters))

        if guess in self.word:
            for i in range(len(self.word)):
                if self.word[i] == guess:
                    self.guessed_word[i] = guess
        else:
            self.wrong_guesses += 1

        remaining = max(0, self.max_wrong - self.wrong_guesses)
        self.status_text.setText(f"Wrong guesses left: {remaining}")
        self.word_text.setText(" ".join(self.guessed_word))

        if "_" not in self.guessed_word:
            self.status_text.setText("YOU WIN! Press Enter to restart")
            self.game_over = True

        elif self.wrong_guesses >= self.max_wrong:
            self.status_text.setText(f"GAME OVER!  {self.word}  Press Enter to restart")
            self.game_over = True


game = HangmanGame()
game.run()