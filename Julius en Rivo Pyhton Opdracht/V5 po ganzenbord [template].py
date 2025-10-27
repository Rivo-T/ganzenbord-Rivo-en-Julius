# Vul hier de namen van je duo in (of enkel je eigen naam als je alleen werkt)
# Naam 1: [Rivo Thijssen]  tm 1.11 af nu bij eerste afbeelding 1.12
# Naam 2: [Julius den Brok]
 
 
# Imports
import random # importeert de random module voor het gooien van een dobbelsteen
import pygame # importeert de pygame module voor het maken van een GUI
 
# --------------- Globale variabelen ---------------

# -------- aantal spelers kiezen
aantal_spelers = int(input("Met hoeveel spelers wil je spelen? (2-4): "))
while aantal_spelers < 2 or aantal_spelers > 4:
    aantal_spelers = int(input("Kies een geldig aantal spelers (2-4): "))

#coordinaten van de vakjes op het bord
pion_posities = [0] * aantal_spelers
 
#wie is er aan de beurd
beurt = 0
oude_beurt = 0
 
#is er een winnaar: 
winnaar = None
 
#dobbelsteen worp waarde
worp = 0

# ------- nieuwe: aparte dobbelsteen waarden om te tonen
ogen1 = 0
ogen2 = 0
 
vakjes = [[160, 683], [286, 683], [356, 683], [415, 683], [482, 683], [545, 683],
[618, 683], [692, 683], [758, 683], [828, 643], [895, 598], [937, 549], [965, 489],
[982, 430], [982, 353], [968, 283], [944, 220], [905, 167], [833, 111], [744, 66],
[664, 62], [597, 62], [536, 62], [464, 62], [398, 62], [335, 62], [265, 66], [198, 94],
[142, 129], [104, 174], [83, 227], [65, 283], [65, 367], [83, 435], [116, 491], [160, 535],
[216, 570], [282, 587], [342, 587], [405, 587], [468, 587], [536, 587], [615, 587],
[692, 587], [755, 578], [816, 528], [863, 458], [877, 402], [874, 335], [856, 283],
[804, 202], [737, 160], [632, 157], [545, 157], [468, 157], [394, 157], [328, 157],
[265, 167], [195, 223], [167, 325], [188, 403], [221, 454], [282, 482], [413, 456]]
 
#tekst voor op het scherm van speciale regels
speciale_tekst = ""
 
#bord afbeelding laden
bord_afbeeldingen = pygame.image.load("Ganzenbord.png")
 
# -------- extra variabele voor gevangenis
gevangenis = [0] * aantal_spelers   # 0 = vrij, >0 = aantal beurten wachten, -1 = wachten tot gepasseerd

# -------- kleuren voor spelers
spelers_kleuren = [
    (255, 0, 0),   # rood
    (0, 0, 255),   # blauw
    (128, 0, 128), # paars
    (0, 0, 0)      # zwart
]
 
# ---------- Pygame Initialisatie ----------
pygame.init()
WINDOW_SIZE = [1200,800]
screen = pygame.display.set_mode(WINDOW_SIZE)
 
pygame.display.set_caption("ganzenbord")
 
done = False
# --------------- Functies ---------------

def beurt_doorgeven(beurt):     #functie om beurt door te geven
    beurt += 1
    if beurt >= aantal_spelers:
        beurt = 0
    return beurt                #geef de nieuwe beurt terug
 
def beweeg_pion(speler, aantal_stappen):    #fuctie om pion te verplaatsen
    global pion_posities
    turn_around = False
    for stap in range(0, aantal_stappen):
        if pion_posities[speler] < len(vakjes) - 1 and not turn_around:
            pion_posities[speler] += 1
        else:
            turn_around = True
       
        if turn_around:
            pion_posities[speler] -= 1
        update_screen("bewegend")
 
def update_screen(situatie):
    screen.fill((255, 255, 255)) #begin met een witte achtergrond
 
    bord_rect = bord_afbeeldingen.get_rect()
    screen.blit(bord_afbeeldingen, bord_rect)
 
    #update het scherm met pionnen en tekst
    for i in range(aantal_spelers):
        speler_x = vakjes[pion_posities[i]][0] + (i*5) # offset zodat ze niet overlappen
        speler_y = vakjes[pion_posities[i]][1] + (i*5)
        kleur = spelers_kleuren[i]
        pygame.draw.circle(screen, kleur, (speler_x, speler_y), 10)
 
    myfont = pygame.font.SysFont(None, 30) #maak een font object aan voor de tekst
 
    if situatie == "bewegend":
        beurt_display = beurt
    else:
        beurt_display = oude_beurt
 
    if pion_posities == [0]*aantal_spelers:
        text = "Druk op spatie om speler 1 te laten beginnen"
        label = myfont.render(text, 1, (0,0,0))
        screen.blit(label, (330, 470))
 
    elif winnaar == None:
        # toon 2 dobbelstenen
        kleur = spelers_kleuren[beurt_display]
        text = f"Speler {beurt_display + 1} gooide: {ogen1} en {ogen2}"
        label = myfont.render(text, 1, kleur)
        screen.blit(label, (400, 470))
 
        kleur = spelers_kleuren[beurt]
        text = "Speler " + str(beurt + 1) + " is aan de beurt"
        label = myfont.render(text, 1, kleur)
        screen.blit(label, (400, 495))
 
        label = myfont.render(speciale_tekst, 1, kleur)
        screen.blit(label, (250, 260))
   
    else:
        kleur = spelers_kleuren[winnaar]
        text = "Speler " + str(winnaar + 1) + " heeft gewonnen !!! "
        label = myfont.render(text, 1, kleur)
        screen.blit(label, (370, 470))
        text = "Druk op Backspace voor een rematch!"
        label = myfont.render(text, 1, (0,0,0))
        screen.blit(label, (370, 495))
 
    pygame.display.flip()    
    pygame.time.wait(120)
 
 
def check_speciale_regels(speler, ogen1, ogen2): #speciale regels
    global speciale_tekst, beurt, oude_beurt, gevangenis
    pos = pion_posities[speler]
 
    # bonus sprong van 2 naar 18
    if pos == 2:
        pion_posities[speler] = 18
        speciale_tekst = f"Speler {speler+1} springt van 2 naar 18!"
 
    # terug naar start bij 6 of 7
    elif pos == 6 or pos == 7:
        pion_posities[speler] = 0
        speciale_tekst = f"Speler {speler+1} terug naar start!"
 
    # slaan als speler op tzelfde vakje komen
    for i in range(aantal_spelers):
        if i != speler and pion_posities[speler] == pion_posities[i]:
            pion_posities[i] = max(0, pion_posities[i] - 10)
            speciale_tekst = f"Speler {speler+1} slaat speler {i+1}!"
 
    # gevangenis op 31
    if pos == 31:
        iemand_verder = any(pion_posities[i] > pos for i in range(aantal_spelers) if i != speler)
        if iemand_verder:
            gevangenis[speler] = 2
            speciale_tekst = f"Speler {speler+1} zit 2 beurten vast!"
        else:
            gevangenis[speler] = -1
            speciale_tekst = f"Speler {speler+1} zit in de gevangenis!"
 
    # dubbel gegooid
    if ogen1 == ogen2:
        oude_beurt = beurt
        speciale_tekst += " Dubbel! Nog een keer!"
        return True

    if pos == 45:          #bij 45 10 stappen terug:doolhof
        pion_posities[speler] -= 10  # 10 terug
        speciale_tekst = f"Speler {speler+1} moet 10 stappen terug!"

    if pos == 58:
        pion_posities[speler] = 0  # dood = terug naar start
        speciale_tekst = f"Speler {speler+1} is doodgegaan en moet opnieuw!"

    if pos == 62:
        # rekensom
        getal1 = random.randint(1, 1000)
        getal2 = random.randint(1, 1000)
        if random.choice([True, False]):
            oplossing = getal1 + getal2
            vraag = f"{getal1} + {getal2}"
        else:
            oplossing = getal1 - getal2
            vraag = f"{getal1} - {getal2}"
        try:
            antwoord = int(input(f"Rekensom speler {speler+1}: {vraag} = "))
            if antwoord == oplossing:
                speciale_tekst = f"Goed! Je blijft op 62!"
            else:
                pion_posities[speler] -= 20  # fout
                speciale_tekst = "Fout! 20 terug!"
        except:
            pion_posities[speler] -= 20
            speciale_tekst = "Fout invoer! 20 terug!"

    return False
 
 
# --------------- Hoofdloop van het spel ---------------
update_screen("normaal")
 
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and winnaar == None:
                speciale_tekst = ""
 
                ogen1 = random.randint(1,6)  # nieuwe: ogen opslaan
                ogen2 = random.randint(1,6)
                worp = ogen1 + ogen2
 
                if gevangenis[beurt] != 0:
                    if gevangenis[beurt] == -1:
                        iemand_verder = any(pion_posities[i] > pion_posities[beurt] for i in range(aantal_spelers) if i != beurt)
                        if iemand_verder:
                            gevangenis[beurt] = 0
                            speciale_tekst = f"Speler {beurt+1} is vrij!"
                        else:
                            speciale_tekst = f"Speler {beurt+1} wacht in gevangenis."
                            oude_beurt = beurt
                            beurt = beurt_doorgeven(beurt)
                    elif gevangenis[beurt] > 0:
                        gevangenis[beurt] -= 1
                        speciale_tekst = f"Speler {beurt+1} nog {gevangenis[beurt]} beurt(en) vast."
                        oude_beurt = beurt
                        beurt = beurt_doorgeven(beurt)
                else:
                    beweeg_pion(beurt, worp)
                    extra_beurt = check_speciale_regels(beurt, ogen1, ogen2)
 
                    if pion_posities[beurt] == 63:
                        winnaar = beurt
                    elif not extra_beurt:
                        oude_beurt = beurt
                        beurt = beurt_doorgeven(beurt)
 
            elif event.key == pygame.K_BACKSPACE:
                pion_posities=[0]*aantal_spelers
                beurt = 0
                oude_beurt = 0
                winnaar = None
                worp = 0
                gevangenis = [0]*aantal_spelers
               
            update_screen("normaal")
           
 
# --------------- Afsluiten van Pygame ---------------
pygame.quit()