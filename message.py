import time
import sys
import random
import os

# Clear terminal function
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# Print floating hearts line above text
def floating_hearts_line(width=50):
    heart_chars = ["💖", "❤️", "💘", "💝"]
    line = ""
    for _ in range(width):
        if random.random() < 0.1:
            line += random.choice(heart_chars)
        else:
            line += " "
    print(line)

# Print text word by word with continuous hearts above
def slow_print_words_with_floating_hearts(text, word_delay=0.3, heart_lines=3):
    words = text.split()
    for word in words:
        # Print random hearts above without interrupting word spacing
        for _ in range(heart_lines):
            floating_hearts_line()
        print(word, end=' ', flush=True)
        time.sleep(word_delay)
    print("\n")

# Main sequence
clear()
slow_print_words_with_floating_hearts("Hello BAA BOII 😄", 0.4)
time.sleep(0.5)

slow_print_words_with_floating_hearts("I made this just for you...", 0.35)
time.sleep(0.5)

slow_print_words_with_floating_hearts("Because I can do this little act for you...", 0.35)
time.sleep(0.5)

slow_print_words_with_floating_hearts("Every interaction with you is special ✨", 0.4)
time.sleep(0.5)

# Ask for input
answer = input("Do you love talking to me... or love me a little? (yes/no): ").lower()
clear()

if answer == "yes":
    slow_print_words_with_floating_hearts("Aww 🥰 I love you more than words can say!", 0.4, heart_lines=2)
elif answer == "no":
    slow_print_words_with_floating_hearts("Hmm... I think you meant YES 😏❤️", 0.4, heart_lines=2)
else:
    slow_print_words_with_floating_hearts("I'll take that as a yes anyway 😄❤️", 0.4, heart_lines=2)

# Final message
slow_print_words_with_floating_hearts(
    "Thank you BAA BOII for being a part of my life 💖. "
    "I know that I'm not enough, while making this I was "
    "thinking I should not do this cuz it would be weird, but yk what, idc. "
    "I can do this for a person that I truly care about. You will be the longest "
    "chapter of my memory... STAY HAPPY AND BLESSED FOR THE REST OF YOUR LIFE (Even without me).",
    0.35,
    heart_lines=3
)