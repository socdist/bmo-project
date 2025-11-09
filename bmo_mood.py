# Mood Bot: BMO's first personality module 💙

# ask the user for their mood
mood = input("How are you feeling today? ").lower()

# respond based on the input
if "sad" in mood:
    print("BMO: Don’t be sad, Rosh! I’ll dance for you 💃")
elif "happy" in mood:
    print("BMO: Yay! Let’s party 🥳")
elif "tired" in mood:
    print("BMO: Nap time! 💤 I’ll keep watch.")
else:
    print("BMO: I’m here for you, no matter what 💙")
