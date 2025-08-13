user_name = input("What is your name? ")
print(f"Hello {user_name}, nice to meet you!")

feeling = input("How are you feeling today? (good/bad): ").lower()

if feeling == "good":
    print("That's great to hear! Keep smiling")
elif feeling == "bad":
    print("I'm sorry to hear that. I hope your day gets better")
else:
    print("Thanks for sharing.")
