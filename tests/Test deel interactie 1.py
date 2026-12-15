# random vraag genereren

import random

vraag = [
    "Kun je een tekst schrijven met al wat je weet over een giraf?",
    "Kun je een tekst schrijven over een vakantie in griekenland?",
    "Kun je een tekst schrijven over een dag zonder internet?",
    "Kun je een tekst schrijven over het Amazone woud?",
    "Wat weet je over de savanne? ",
    "",
]

antwoorden = random.choice(vraag)
print(antwoorden)

gebruiker = input()

print(
    f"Je kan je antwoord BEHOUDEN, VERBETEREN MET AI of je kan het laten  HERSCHRIJVEN EN AANVULLEN."
)
keuze = input()
print("verwerken antwoord")
