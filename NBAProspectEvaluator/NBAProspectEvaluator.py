#NBAProspectEvaluator.py


"""This program will evaluate different NBA draft prospects and determine
when they should be drafted."""




print("Welcome to the NBA Draft Prospect Evaluator!")
position1 = input("What position do you play? Type \"Guard\", \"Forward\", or \"Center\" .")

position1 = position1.upper()

if position1 == "GUARD":
    ppg1 = float(input("What is your points per game average?"))
    apg1 = float(input("What is you assists per game average?"))
    threepoint1 = float(input("What is your three point percentage?"))
    
    if ppg1 >= 18:
        if apg1 >= 6:
            if threepoint1 >= 38:
                print("Scouting Result: Lottery Pick") 
        
            if threepoint1 < 38:
                print("Scouting Result: First-Round Prospect")
        
        if apg1 < 6:
            print("Scouting Result: Scoring Specialist")
        
    if ppg1 < 18:
        if apg1 >= 7:
            print("Scouting Result: Pass-First Prospect")
        
        if apg1 < 7:
            print("Scouting Result: Need More Development")
        
if position1 == "FORWARD":
   ppg2 = float(input("What is your points per game average?"))
   rpg1 = float(input("What is your rebounds per game average?"))
   shootpercent1 = float(input("What is your shooting percentage?"))
   
   if ppg2 >= 15:
        if rpg1 >= 7:
            if shootpercent1 >= 50:
                print("Scouting Result: Lottery Pick")
        
            if shootpercent1 < 50:
                print("Scouting Result: First-Round Prospect")
        
        if rpg1 < 7:
           print("Scouting Result: Offensive Specialist")
        
   if ppg2 < 15:
        if rpg1 >= 9:
            print("Scouting Result: Defensive Prospect")
        
        if rpg1 < 9:
            print("Scouting Result: Need More Development")

if position1 == "CENTER":
    rpg2 = float(input("What is your rebounds per game average?"))
    bpg1 = float(input("What is your blocks per game average?"))
    shootpercent2 = float(input("What is your shooting percentage?"))
    
    if rpg2 >= 10:
        if bpg1 >= 2:
            if shootpercent2 >= 55:
                print("Scouting Result: Lottery Pick")
            
            if shootpercent2 < 55:
                print("Scouting Result: First-Round Prospect")
        if bpg1 < 2:
            print("Scouting Result: Strong Rebounding Prospect")
    if rpg2 < 10:
        if bpg1 >= 2.5:
            print("Scouting Result: Defensive Specialist")
            
        if bpg1 < 2.5:
            print("Scouting Result: Need More Development")
    
    
    
    
    
    
    
    
    
    
    