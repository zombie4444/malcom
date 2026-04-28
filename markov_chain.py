import random

class MarkovChain:
    def __init__(self):
        self.state_transition_table = {}

    def learn(self, text):
        words = text.split()
        for i in range(len(words) - 1):
            current_word = words[i]
            next_word = words[i + 1]
            if current_word not in self.state_transition_table:
                self.state_transition_table[current_word] = {}
            if next_word not in self.state_transition_table[current_word]:
                self.state_transition_table[current_word][next_word] = 0
            self.state_transition_table[current_word][next_word] += 1

    def calculate_probability(self, current_word, next_word):
        if current_word not in self.state_transition_table:
            return 0
        total_transitions = sum(self.state_transition_table[current_word].values())
        return self.state_transition_table[current_word].get(next_word, 0) / total_transitions

    def generate_text(self, starting_word, length=50):
        current_word = starting_word
        output = [current_word]
        for _ in range(length - 1):
            if current_word not in self.state_transition_table:
                break
            next_words = list(self.state_transition_table[current_word].keys())
            probabilities = [self.calculate_probability(current_word, word) for word in next_words]
            current_word = random.choices(next_words, weights=probabilities)[0]
            output.append(current_word)
        return ' '.join(output)

    def get_transition_table(self):
        return self.state_transition_table
