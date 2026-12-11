
from storage import load_text, save_report
from generator import get_top_words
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

    if command == "":
        print("Введите команду: <команда>")

    elif command.startswith("load "):
        path = command[5:].strip()
        text = load_text(path)
        words = split_words(text)
        print("Файл загружен")

    elif command.startswith("save "):
        path = command[5:].strip()
        frequencies = count_words(words)
        text = "\n".join(
            [f"{word}: {count}" for word, count in frequencies.items()]
        )
        save_report(path, text)
        print("Отчёт сохранён")

    elif command.startswith("top "):
        n = int(command[4:].strip())
        print(get_top_words(" ".join(words), n))

    elif command.startswith("add "):
        words = add(command, words)

    elif command == "report":
        long_words = [word for word in words if len(word) > 4]
        word_lengths = [len(word) for word in words]

        print(
            f"Слова: {report(words)}\n"
            f"Длины: {word_lengths}\n"
            f"Длиннее 4: {long_words}\n"
            f"Уникальные: {unique(words)}"
        )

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