import collections.abc
import collections
import sys
import spacy

# 1. Compatibility Fix for Python 3.10+
try:
    collections.Hashable = collections.abc.Hashable
except AttributeError:
    pass

# 2. Check if spaCy model is installed
try:
    spacy.load("en_core_web_sm")
except OSError:
    print("\n[!] Error: English model not found.")
    print("Please run this command in your terminal first:")
    print("python -m spacy download en_core_web_sm")
    sys.exit()

from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

# 3. Initialize the Bot
chatbot = ChatBot(
    "Assistant",
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    database_uri='sqlite:///database.sqlite3'
)

# 4. Training
print("Training... please wait (this takes a minute on first run)")
trainer = ChatterBotCorpusTrainer(chatbot)
trainer.train("chatterbot.corpus.english")

# 5. The Loop
print("\n--- Bot Ready! Type 'exit' to quit ---\n")
while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit']:
        break
    
    response = chatbot.get_response(user_input)
    print(f"Bot: {response}")
