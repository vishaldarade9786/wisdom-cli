import random
quotes = [
"We suffer more in imagination than in reality. - Seneca",
    "The unexamined life is not worth living. - Socrates",
    "He who has a why to live can bear almost any how. - Nietzsche",
    "Focus is the art of knowing what to ignore. - James Clear"
]
def get_wisdom():
    print("\n---Daily Wisdom---")
    print(random.choice(quotes))
    print("------------------\n")

if __name__ == "__main__":
    get_wisdom()
