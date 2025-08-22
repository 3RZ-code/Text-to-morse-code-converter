import time

morse_dict = {
    "A": ".-",    "B": "-...",  "C": "-.-.",  "D": "-..",
    "E": ".",     "F": "..-.",  "G": "--.",   "H": "....",
    "I": "..",    "J": ".---",  "K": "-.-",   "L": ".-..",
    "M": "--",    "N": "-.",    "O": "---",   "P": ".--.",
    "Q": "--.-",  "R": ".-.",   "S": "...",   "T": "-",
    "U": "..-",   "V": "...-",  "W": ".--",   "X": "-..-",
    "Y": "-.--",  "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--",
    "4": "....-", "5": ".....", "6": "-....", "7": "--...",
    "8": "---..", "9": "----.", " " : " "
}


print("Hi this program will let you convert your message to morse code")

stop = False

while stop != True:
    message = input("Write your message: ")
    for character in message:
        try:
            print(morse_dict[character.upper()])
        except KeyError:
            continue
        else:
            if character != " ":
                time.sleep(1)
            else:
                time.sleep(3)
    msg = input("Do you want to stop? [y/n]: ")
    if msg.lower() == "y":
        break