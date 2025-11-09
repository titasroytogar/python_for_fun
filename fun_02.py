# import random 
# name = input ("What is your name?")
# print("Good Luck!", name )
# words = ["rainbow", "computer","science","programming","python","mathmetics", "player ","condition ","reverse","water",
#          "board","geeks"]
# word = random.choice(words)
# print("Guess the character")
# print("This word")
# print("rainbow", "computer","science","programming","python","mathmetics", "player ","condition ","reverse","water",
#          "board","geeks")
# guesses= ""
# turns = 12 
# while turns >0:
#     failed =0 
#     for char in word:
#         if char in guesses:
#             print(char, end="")
#         else:
#             print ("_")
#             failed +=1 
#     if failed ==0 :
#         print ("You Win ")
#         print ("The word is :", word )
#         break 
#     print()
#     guess =input ("guess a character :")
#     guesses+= guess
#     if guess not in word:
#         turns -= 1
#         print ("Wrong ")
#         print ("You have ", + turns, "More guesses")
#         if turns==0:
#             print ("You lose")