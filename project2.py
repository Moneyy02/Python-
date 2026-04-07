# rock paper scissor game
import random;

item_list = ["rock" , "paper", "scissor"]
choice = input("choose one  \n 1. rock \n 2. paper \n 3.scissor \nenter your choice here :")
comp_choice = random.choice(item_list)

print(f"user choice : {choice}, computer choice : {comp_choice}")

if choice==comp_choice:
    print("result :   tie")

elif choice=="rock":
    if comp_choice =="paper":
        print("result :  computer won")
    else:
        print("result :  you won")

elif choice=="paper":
    if comp_choice =="scissor":
        print("result :  computer won")
    else:
        print("result :  you won")


elif choice=="scissor":
    if comp_choice =="rock":
        print("result :  computer won")
    else:
        print("result :  you won")
