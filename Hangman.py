from random import choice as ch
from nltk.corpus import words as wd
import time

def afisare_initiala(guess_word):
    afisare = []
    for i in range(len(guess_word)):
        if i == 0 or i == len(guess_word) - 1:
            afisare.append(guess_word[i])
        else:
            afisare.append("_")
    return afisare

def desen_spanzuratoare(attempts, lungime_cuvant):
    etape = [
        """
           -----
           |   |
               |
               |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
               |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|   |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
               |
        =========
        """
    ]

    total_attempts = lungime_cuvant + 3
    progres = total_attempts - attempts
    index = int(progres * (len(etape) - 1) / (total_attempts - 1))
    print(etape[index])



word_list = wd.words()
filtered_words = [w.lower() for w in word_list if w.isalpha()]
#print(filtered_words)
play_Again = "Da"
word_to_guess = []
while play_Again == "Da":
    bec = 0
    guess_word = ch(filtered_words)

    word_to_guess = afisare_initiala(guess_word)
    max_attempts = len(word_to_guess) + 3
    attempts = len(guess_word) + 3
    guessed_letters = 0
    list_of_letters = set()
    litere_gresite = []
    print("Cuvantul de ghicit: " + " ".join(afisare_initiala(guess_word))
          + " \nincercari ramase: " + str(attempts) +
          " \nlitere ghicite: " + str(guessed_letters))

    while attempts > 0:
        desen_spanzuratoare(attempts, len(guess_word))

        print("\n" + "-" * 40)
        print("Cuvânt curent:", " ".join(word_to_guess))
        print("Încercări rămase:", attempts)
        print("Litere ghicite:", guessed_letters)
        print("-" * 40)

        letter = input("Guess a letter: ").lower()
        if not letter.isalpha() or len(letter) !=1:
            print("Te rog introdu o singura litera: ")
            continue

        if letter in list_of_letters:
            print("Ai incercat deja aceasta litera! ")
            continue

        if letter in guess_word:
            guessed_letters += 1
            print("Felicitari! Litere ghicite: " + str(guessed_letters))
            for i in range(len(guess_word)):
                if letter == guess_word[i]:
                    word_to_guess[i] = letter

            print("Cuvant curent: " + " ".join(word_to_guess))
            list_of_letters.add(letter)

        else:
            print("Gresit! Mai incearca!")
            attempts -= 1
            print("Incercari ramase: " + str(attempts))
            litere_gresite.append(letter)
            list_of_letters.add(letter)
            print("Litere greșite:", ", ".join(litere_gresite))

        all_guessed_letters = all(l in list_of_letters for l in guess_word)

        if all_guessed_letters:
            print("\nVerificăm cuvântul...")
            time.sleep(1)
            print("Toate literele sunt corecte!")
            time.sleep(1)
            print("🎉 Felicitări! Ai ghicit cuvântul:", guess_word)
            bec = 1
            break

    if attempts == 0:
                for i in range(3):
                    print("Spânzurătoarea se completează...")
                    time.sleep(1)
                desen_spanzuratoare(0, len(guess_word))  # desen complet
                print("\nAi pierdut! Cuvântul era:", guess_word)
                bec = 1

    if bec == 1:
        play_Again = input("Vrei sa mai joci? \n Da? Nu?")

