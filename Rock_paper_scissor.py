# Rock Paper Scissor
from random import randint
while 1:
    player = input("player make your move :").lower()
    rand_num = randint(0,2)
    if rand_num == 0:
        computer = 'rock'
    elif rand_num == 1:
        computer = 'paper'
    else :
        computer = 'scissors'
    print(f'Computer Player {computer}')

    if player == computer:
        print("Its a Tie---!")
    elif player =='rock':
        if computer == 'paper':
            print("computer wins....!")
        else:
            print("player win....!")
    elif player =='paper':
        if computer == 'scissors':
            print("computer wins....!")
        else:
            print("player win....!")
    elif player =='scissors':
        if computer == 'rock':
            print("computer wins....!")
        else:
            print("player win....!")
    else:
        print("Invalid Move....!")