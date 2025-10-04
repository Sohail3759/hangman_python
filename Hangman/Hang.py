import random
import hangman_stages

word_list = ["apple", "bridge", "circle", "dream", "echo", "flame", "giant", "hope", "island", "jungle", "king", "light", "mirror", "night", "ocean", "peace", "quest", "river", "stone", "truth"]

chosen_word = random.choice(word_list)

print(chosen_word)

display=[]
for i in chosen_word:
    display+="_"
print(display)

lives =6
game_over = False


# while not game_over:
#     guessed_letter = input("guess a letter to check: ").lower()
#     for position in range(len(chosen_word)):
#         letter = chosen_word[position]
#         if letter == guessed_letter:
#             display[position]= guessed_letter
#     print(display)    
#     if guessed_letter not in chosen_word:
#         lives-= 1
#         # print("remaining lives: ",lives)
#         print(hangman_stages.stages[lives])
#         print("wrong word")
#         if lives ==0:
#             game_over=True
#             print("you lose")  
#     if '_' not in display:
#             game_over=True
#             print("you won")  


def hangman(chosen_word,lives,game_over):
     while not game_over:
          guessed_letter= input("guess a letter:").lower()
          for position in range(len(chosen_word)):  
               letter = chosen_word[position]
               if letter == guessed_letter:
                    display[position]=guessed_letter
                    print(display)      
          if guessed_letter not in chosen_word:
               lives-=1
               print("wrong word\nremaining lives:",lives)
               print(hangman_stages.stages[lives])   
               if lives ==0:
                    print("you lose")   
          if '_' not in display:
               game_over= True
               print("you won! lives:",lives)
               print(hangman_stages.stages[lives])   


hangman(chosen_word,lives,game_over)




