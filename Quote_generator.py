import random

print("===== RANDOM QUOTE GENERATOR =====")

quotes = [
    "The best way to predict the future is to create it. - Peter Drucker",
    "It always seems impossible until it's done. - Nelson Mandela",
    "Believe you can and you're halfway there. - Theodore Roosevelt",
    "Dream big and dare to fail. - Norman Vaughan",
    "Great things are done by a series of small things brought together. - Vincent van Gogh",
    "Success is not final, failure is not fatal: it is the courage to continue that counts. - Winston Churchill",
    "Do what you can, with what you have, where you are. - Theodore Roosevelt",
    "The secret of getting ahead is getting started. - Mark Twain",
    "Don't watch the clock; do what it does. Keep going. - Sam Levenson",
    "It does not matter how slowly you go as long as you do not stop. - Confucius",
    "Your time is limited, so don't waste it living someone else's life. - Steve Jobs",
    "Hardships often prepare ordinary people for an extraordinary destiny. - C.S. Lewis",
    "Everything you've ever wanted is on the other side of fear. - George Addair",
    "If you can dream it, you can do it. - Walt Disney",
    "The future depends on what you do today. - Mahatma Gandhi",
    "Opportunities don't happen. You create them. - Chris Grosser",
    "Stay hungry, stay foolish. - Steve Jobs",
    "Action is the foundational key to all success. - Pablo Picasso",
    "The only way to do great work is to love what you do. - Steve Jobs",
    "What we think, we become. - Buddha",
    "You miss 100% of the shots you don't take. - Wayne Gretzky",
    "If opportunity doesn't knock, build a door. - Milton Berle",
    "Everything is possible for the willing heart. - John Heywood",
    "A journey of a thousand miles begins with a single step. - Lao Tzu",
    "Discipline is the bridge between goals and accomplishment. - Jim Rohn"
]

while True:
    choice = input("\nPress enter for a quote or Q to quit: ")

    if choice.lower() == 'q':
        print("Thanks for using Quote generator!")
        break

    quote = random.choice(quotes)
    print("\nYour Random Quote.")
    print(quote)