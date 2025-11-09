# import random
# from collections import Counter

# # Cleaned word list
# Somewords = [
#     "apple", "banana", "mango", "strawberry", "orange", "grape",
#     "pineapple", "apricot", "lemon", "coconut", "watermelon",
#     "cherry", "papaya", "berry", "peach", "lychee", "muskmelon"
# ]

# word = random.choice(Somewords)
# letterGuessed = ""

# if __name__ == "__main__":
#     print("Guess the word! HINT: It's a fruit 🍎")
#     for i in word:
#         print("_", end=" ")
#     print()

#     chances = len(word) + 2
#     flag = 0

#     try:
#         while chances != 0 and flag == 0:
#             print()
#             chances -= 1

#             guess = input("Enter a letter to guess: ").lower()

#             if not guess.isalpha():
#                 print("Enter only a LETTER")
#                 continue
#             elif len(guess) > 1:
#                 print("Enter only a SINGLE letter")
#                 continue
#             elif guess in letterGuessed:
#                 print("You have already guessed that letter")
#                 continue

#             # Add guess if correct
#             if guess in word:
#                 k = word.count(guess)
#                 for _ in range(k):
#                     letterGuessed += guess

#             # Print the word with guessed letters
#             for char in word:
#                 if char in letterGuessed:
#                     print(char, end=" ")
#                 else:
#                     print("_", end=" ")
#             print()

#             # Check if all letters are guessed
#             if Counter(letterGuessed) == Counter(word):
#                 print("\nThe word is:", word)
#                 print("🎉 Congratulations, You won!")
#                 flag = 1
#                 break

#         if chances <= 0 and Counter(letterGuessed) != Counter(word):
#             print("\nYou lost! Try again.")
#             print("The word was:", word)

#     except KeyboardInterrupt:
#         print("\nBye! Try again later.")
