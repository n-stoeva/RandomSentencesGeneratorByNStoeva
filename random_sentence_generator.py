import random

def random_sentence(words):
    return random.choice(words)

names = ["Peter", "Michell", "Jane", "Steve"]
places = ["Sofia", "Plovdiv", "Varna", "Burgas"]
verbs = ["eats", "holds", "sees", "plays with", "brings"]
nouns = ["stones", "cake", "apple", "laptop", "bikes"]
adverbs = ["slowly", "diligently", "warmly", "sadly", "rapidly"]
details = ["near the river", "at home", "in the park"]

print("Hello, this is your first random sentence:")

while True:
    random_name = random_sentence(names)
    random_place = random_sentence(places)
    random_verb = random_sentence(verbs)
    random_noun = random_sentence(nouns)
    random_adverb = random_sentence(adverbs)
    random_detail = random_sentence(details)

    print(f"{random_name} from {random_place} {random_adverb} {random_verb} {random_noun}.")
    print(f"{input("Click [Enter] to generate a new one.")}")