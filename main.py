#1. Import the random module
import random

#2. Create Subject

subjects = [
    "Shahrukh khan",
    "Virat kohli",
    "Nirmala sitaraman",
    "A mumbai cat",
    "A group of monkeys",
    "Prime minister modi",
    "Auto rikshaw driver from delhi"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declare wars",
    "orders",
    "celebrates",
]

places_or_things = [
    "at Red fort",
    "mumbai local train",
    "at Ganga ghaat",
    "momos",
    "bangladesh",
    "a plate of samosa",
    "at india gate",
]

#3. start the headlines generation loop

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headlines = f"BREAKING NEWS :{subject} {action} {place_or_thing}"
    print("\n" + headlines)

    user_input = input("Do you want to another headlines? (yes/no)").strip().lower()
    if user_input == "no":
        break

# good bye msg
print("\n Thanks For Using Fake Headlines Generator , Have a Fun Day ")

