import random
rock=0
paper=1
scissor=2
game_images=[rock,paper,scissor]
user_input=int(input("Enter your choice:type 0 for rock,1 for paper,2 for scissor"))
computer_choice=random.randint(0,2)
if(user_input>=3 and computer_choice<0):
    print("you entered invalid number,you lose:")
else:
    print(game_images[user_input])
    print("Computer choice:")
    print(game_images[computer_choice])
    if(computer_choice==user_input):
        print("It is a draw")
    elif(computer_choice==0 and user_input==2):
        print("you loose")
    elif(computer_choice==2 and user_input==0):
        print("you win")
    elif(computer_choice>user_input):
        print("you lose")
    elif(user_input>computer_choice):
        print("you win")
