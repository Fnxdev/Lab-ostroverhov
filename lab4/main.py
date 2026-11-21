import random
from words_data import HELP_TEXT, TIPS

random.seed(46)

def show_help():
    print(HELP_TEXT)

def count_chars(text, with_spaces=True):
    if with_spaces:
        return len(text)
    return len(text.replace(" ", ""))

def add(command, words):
    text = command[3:].strip()
    words.extend(split_words(text))
    return words
def unique(words):
    return set(words)
    
def random_tip():
    print(random.choice(TIPS))

def add_word(freq, w):
    if w in freq:
        freq[w] += 1
    else:
        freq[w] = 1
def report(words):
    return count_words(words)
def split_words(text):
    return text.split()

def count_words(words):
    freq = {}
    for w in words:
        add_word(freq, w)
    return freq

def process_command(command, words):
    running = True

    long_words = [w for w in words if len(w) > 4]
    word_lengths = [len(w) for w in words]
    
    if command == "":
        print("Введите Команду: <команда>")
    elif command.startswith("add"):
        words = add(command, words)
    elif command == "report":
        print(f" Cлова:      {report(words)},\n Длинна:     {word_lengths}, \n Более 4:    {long_words}, \n Уникальные: {unique(words)} ")
        
    elif command == "help":
        show_help()

    elif command == "tip":
        random_tip()

    elif command == "exit":
        running = False

    else:
        print("Неизвестная команда")
    
    return words, running


def main():
    words = []
    running = True

    while running:
        command = input("Введите Команду: ").strip()
        words, running = process_command(command, words)



if __name__ == "__main__":
    main()