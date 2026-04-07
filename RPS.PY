import random
print("welcome to the R/P/S game show")
print("""
    ╔═══════════════════════════════════╗
    ║   ROCK  PAPER  SCISSOR GAME       ║
    ╚═══════════════════════════════════╝
    
    ✊ ROCK        ✌ SCISSORS        ✋ PAPER
""")
list_of_items=[1,2,3]

penalty_amount=0
Total_penalty_amount=0
user_score=0
Total_user_score=0
while True:
    comp_choice=random.choice(list_of_items)

    user_choice=int(input("please enter the user choice: 1 for rock, 2 for scissor, and 3 for paper "))
    if user_choice>=4 or user_choice<0:
         print("invalid number,user losses")
    elif user_choice == comp_choice:
        print("It's Draw")
    elif (user_choice == 1 and comp_choice == 2) or \
     (user_choice == 2 and comp_choice == 3) or \
     (user_choice == 3 and comp_choice == 1):
        print("user wins")
        user_score+=1
        print(f"The score gained by the user is {user_score}")
    else:
         print("user losses")
         penalty_amount+=50
         print(f"The user has to pay the penalty amount {penalty_amount}")
         
    continue_play=input("Do you want to play again . Type (y/n):")
    if continue_play=='y':
        print("okay, let's continue your game")
        
         
    else:
        print("YOU PLAYED VERY WELL.GOOD LUCK")
        break

Total_user_score+=user_score
Total_penalty_amount+=penalty_amount
print(f"THE TOTAL PENALTY AMOUNT YOU HAVE TO PAY IS {Total_penalty_amount}")

print(f"THE TOTAL SCORE GAINED BY THE USER IS {Total_user_score}")
