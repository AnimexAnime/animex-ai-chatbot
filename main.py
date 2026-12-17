"""ANiMExANiME Universe TECH - AI Chatbot. Free, private, offline. TSGG community."""
import random, re
INTENTS=[
 (r"\b(hi|hello|hey)\b", ["Hello, hero! Welcome to ANiMExANiME Universe TECH.","Hey! Ready for a quest?"]),
 (r"\b(game|play|quest)\b", ["Try Pixel Quest in our GitHub projects!","Games are our universe. What genre do you love?"]),
 (r"\b(ai|robot|machine learning)\b", ["Our AI projects run offline and privately in pure Python.","AI plus privacy is the mission."]),
 (r"\b(password|security|cyber|safe)\b", ["Use long unique passwords and turn on two-factor authentication.","Never reuse passwords. Check our Password Strength Checker."]),
 (r"\b(anime|manga)\b", ["Anime powers our creativity. Action, sci-fi, or slice of life?","ANiMExANiME forever!"]),
 (r"\b(bye|goodbye)\b", ["See you in the Universe, hero!"]),
]
def reply(text):
    t=text.lower()
    for pattern, answers in INTENTS:
        if re.search(pattern, t): return random.choice(answers)
    return "I am learning. Ask me about games, AI, anime, or cybersecurity."
if __name__=="__main__":
    print("ANiMExANiME Bot - type bye to exit")
    while True:
        msg=input("You: ")
        print("Bot:", reply(msg))
        if "bye" in msg.lower(): break
