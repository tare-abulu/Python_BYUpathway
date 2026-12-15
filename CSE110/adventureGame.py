"""
    Added username and kept track of user paths.
    
    Author: Abulu Tare Jennifer
    Purpose: Build an adventure game
"""


username = input("Hello Adventurer! Enter your player name: ")
print()
experience = input(f"{username.upper()}, choose a path (LEFT OR RIGHT)? ")
print()
experience = experience.lower()


path = ""


if experience == "left":
    print (f"{username.upper()}, you chose a path no one had before, go forth! Be cautious it is dark!!")
    
    print()
    path = experience
    
    experience = input("The path ahead is dark , do you need a MODERN TORCH LIGHT or an OIL LAMP? ")      
    if experience.lower() == "modern torch light":
        path = path + ", "+ experience
        
        print()
        print(f"{username.upper()}, your path is bright and your journey only just begun, Keep On!")
        print()
        
        experience = input("Do you want to give up (YES/NO)? ")
        if experience.lower() == "yes":
            path = path + ", " + experience
            
            print()
            print(f"Oh! {username.upper()}, you chose to give up. You gave up the treasure.")
            print(f"These are the paths you took, {path.upper()}")    
                   
        elif experience.lower() == "no":
            path = path + ", " + experience
            
            print(f"Yes, move ahead {username.upper()}! The treasure is just behind the door.")
            print()
            print(f"{username.upper()}! These are the paths you took, {path.upper()}")
        else:
            print(f"{username.upper()}! Invalid choice")               
    elif experience.lower() == "oil lamp":
        path = path + ", " + experience
        
        print()
        print(f"Yayy! The path is bright and clear.")
        print(f"Oh no, {username.upper()}! Here comes the wind..")
        print("SWOOSH...And the oil lamp goes off.")
        print()
        
        experience = input("Do you want to give up (YES/NO)? ")
 
        if experience.lower() == "yes":
            path = path + ", " + experience
            
            print(f"Oh! {username.upper()}, you chose to give up. You gave up the treasure.")
            print()
            print(f"These are the path you took, {path.upper()}")
            
        elif experience.lower() == "no":
            
            path = path + ", " + experience
            print()
            print(f"Yes, move ahead {username.upper()}! The treasure is just behind the door.")
            print("You're brave adventurer!")
            print()
            print(f"These are the paths you took, {path.upper()}")
            
        else:
            print(f"{username.upper()}! Invalid choice!!")
    else:
        print(f"{username.upper()}! Invalid choice!!")
                
elif experience == "right":
        path = experience
        print(f"{username.upper()}!!!")
        print("RUN!!!")
        print(f"You encountered the illusion bats, try not to look into their eyes.")
        print()
        
        experience = input(f"{username.upper()}, you're running low on energy, do you need WATER or ENERGY BAR? ")  
        if experience.lower() == "water":
            path = path + ", " + experience
            
            print()
            print("Good Choice! You're no longer dehydrated, keep running ahead.")
            print(f"{username.upper()}, you finally outran the illusion bats, PHEW!")
            print("Watch out! Thud! You hit the door.")
            print()
            
            experience = input("The treasure lies behind the door, say the magic word (TIP: 'OPEN SESAME or ABRACADABRA')? ")
            if experience.lower() == "open sesame":
                path = path + ", " + experience
                print()
                print("SUCCESS!")
                print(f"Welcome! {username.upper()}")
                print("Freely select amongst the treasures. Do not be GREEDY!")
                print()
                print(f"These are the paths you took, {path.upper()}")
            elif experience.lower() == "abracadabra":
                path = path + ", " + experience
                print()
                print("Entry Denied!")
                print("You've lost your chance! Try Again.") 
                print()
                print(f"These are the paths you took, {path.upper()}")
            else:
                print(f"{username.upper()}! Invalid Choice.")
        elif experience.lower() == "energy bar":
            path = path + ", " + experience
            print()
            print(f"Fun fact: {username.upper()}, do you know energy bars contain caffeine?")
            print("You've replenished your energy! Continue running..")
            print("Oh No! There's a cliff ahead, it's too late to turn back.")
            print()
            
            experience = input(f"{username.upper()}, There's only two option to avoid the illusion bats, choose wisely, JUMP DOWN  or FACE OFF? ")
            if experience.lower() == "jump down":
                path = path + ", " + experience
                print()
                print("You're freefalling..Ahhhhh")
                print("Prepare to hold your breath, there's a sea below.")
                print("I forgot to ask.. Ahem.. Can you Swim?")
                print("Dunk! Splash!")
                print()
                print(f"{username.upper()}! These are the paths you took, {path.upper()}")
            
           
            elif experience.lower() == "face off":
                 path = path + ", " + experience
                 print()
                 print("Here comes the illusion bats")
                 print("No one can escape the illusions.")
                 print("Game Over!")
                 print()
                 print(f"{username.upper()}! These are the paths you took, {path.upper()}")
            else:
                print(f"{username.upper()}! Invalid choice.")                           
       
        else:
            print(f"{username.upper()}! Invalid choice.")                       
else:
        print(f"{username.upper()}, you've entered an invalid input. TRY AGAIN!")           
        
        
        
        