import random

class Quiz:
    def __init__(self):
        self.questions = []
        self.score = 0  # score ni self lo pettukovali

    def add_question(self, question, answer):
        self.questions.append((question, answer)) # tuple ga append cheyali

    def play(self):
        random.shuffle(self.questions) # self.questions shuffle cheyali

        for q, a in self.questions:
            ans = input(q + " ") # space ivvadam better

            if ans.lower() == a.lower(): # lower() ki () kavali
                self.score += 1 # self.score use cheyali

        print("Score:", self.score) # self.score print cheyali

quiz = Quiz()

quiz.add_question("Capital of India?", "Delhi")
quiz.add_question("2+2?", "4")

quiz.play()