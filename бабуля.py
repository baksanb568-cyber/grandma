import random


def deaf_grandma():
    print("ЧЕГО СКАЗАТЬ-ТО ХОТЕЛ, МИЛОК?")

    goodbye_count = 0

    while True:
        user_input = input()


        if user_input == "":
            print("АСЬ?! ГОВОРИ ГРОМЕ, ВНУЧЕК!")
            continue

        if user_input.isupper():
            if user_input == "ПОКА!":
                goodbye_count += 1

                if goodbye_count == 3:
                    print("ДО СВИДЕНИЯ, МИЛЫЙ!")
                    break
                else:
                    year = random.randint(1930, 1950)
                    print(f"НЕТ, НИ РАЗУ С {year} ГОДА!")
            else:
                year = random.randint(1930, 1950)
                print(f"НЕТ, НИ РАЗУ С {year} ГОДА!")
                goodbye_count = 0
        else:
            print("АСЬ?! ГОВОРИ ГРОМЕ, ВНУЧЕК!")
            goodbye_count = 0


if __name__ == "__main__":
    deaf_grandma()