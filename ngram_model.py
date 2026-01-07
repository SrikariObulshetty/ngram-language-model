from collections import defaultdict
import random

class NGramModel:
    def __init__(self, n=5):
        self.n = n
        self.model = defaultdict(list)

    def train(self, words):
        for i in range(len(words) - self.n):
            context = tuple(words[i:i + self.n - 1])
            next_word = words[i + self.n - 1]
            self.model[context].append(next_word)

    def generate(self, seed, length=40):
       seed_words = seed.lower().split()
       result = seed_words.copy()

       for _ in range(length):
          for context_size in range(self.n - 1, 0, -1):
            context = tuple(result[-context_size:])
            if context in self.model:
                next_word = random.choice(self.model[context])
                result.append(next_word)
                break
            else:
              break

       return " ".join(result)

