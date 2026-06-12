"""
projekt_2.py: druhý projekt do Engeto Online Python Akademie

author: Tvoje Jméno
email: tvuj.email@seznam.cz
"""
import random

tajne_cislo = ""

prvni_cislice = str(random.randint(1, 9))
tajne_cislo = tajne_cislo + prvni_cislice

while len(tajne_cislo) < 4:
    nahodna_cislice = str(random.randint(0, 9))
    if nahodna_cislice not in tajne_cislo:
        tajne_cislo = tajne_cislo + nahodna_cislice

print("Hi there!")
print("----------------------------------------")
print("I've generated a random 4 digit number for you.")
print("Let's play a bulls and cows game.")
print("----------------------------------------")

pocet_pokusu = 0

while True:
    print("Enter a number:")
    print("----------------------------------------")
    tip = input(">>> ")
    
    if len(tip) != 4:
        print("----------------------------------------")
        continue
        
    if tip[0] == "0":
        print("----------------------------------------")
        continue
        
    cislice_v_poradku = True
    for znak in tip:
        if znak not in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            cislice_v_poradku = False
            
    if cislice_v_poradku == False:
        print("----------------------------------------")
        continue
        
    if (tip[0] == tip[1] or tip[0] == tip[2] or tip[0] == tip[3] or
        tip[1] == tip[2] or tip[1] == tip[3] or
        tip[2] == tip[3]):
        print("----------------------------------------")
        continue
        
    pocet_pokusu = pocet_pokusu + 1
    
    bulls = 0
    cows = 0
    
    if tip[0] == tajne_cislo[0]:
        bulls = bulls + 1
    elif tip[0] in tajne_cislo:
        cows = cows + 1
        
    if tip[1] == tajne_cislo[1]:
        bulls = bulls + 1
    elif tip[1] in tajne_cislo:
        cows = cows + 1
        
    if tip[2] == tajne_cislo[2]:
        bulls = bulls + 1
    elif tip[2] in tajne_cislo:
        cows = cows + 1
        
    if tip[3] == tajne_cislo[3]:
        bulls = bulls + 1
    elif tip[3] in tajne_cislo:
        cows = cows + 1
        
    if bulls == 4:
        if pocet_pokusu == 1:
            slovo_pokus = "guess"
        else:
            slovo_pokus = "guesses"
            
        print("Correct, you've guessed the right number")
        print("in " + str(pocet_pokusu) + " " + slovo_pokus + "!")
        print("----------------------------------------")
        print("That's amazing!")
        break
        
    else:
        if bulls == 1:
            text_bulls = "bull"
        else:
            text_bulls = "bulls"
            
        if cows == 1:
            text_cows = "cow"
        else:
            text_cows = "cows"
            
        print(str(bulls) + " " + text_bulls + ", " + str(cows) + " " + text_cows)
        print("----------------------------------------")