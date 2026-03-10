def beg():
    Mimi = [2012,
            "--- Mimi was BEYOND obese, and was notorious for only moving if there was food involved.",
            "--- Mimi was a beautiful grey tigress. \nPerhaps she was fat so we could better appreciate her fur.",
            "--- Mimi was the sweetest whale to exist, she'd start purring at just a sight of one of us. \nDoubt the vets agree though.",
            "--- Mimi once ran away for three whole hours. \nObviously the only way she was found was by luring her in with food. \nWhat a surprise."]
    Uifi = [2016,
            "--- Uifi is a big muscular cat, slim but powerfull. \nHow else would he be able to climb the window to the house next door?",
            "--- Uifi outshines most of every artwork with his simple, yet elegant, black and white design. \nHe became known for his black half-moustache.",
            "--- Uifi takes the frase (scaredy cat) to a whole 'nother level; \nBut you'd hardly find a cat as loving as him.",
            "--- Uifi, traumatized by the sheer presence of Sandra, once found himself stuck in having to choose between going to the bathroom and running away from said Sandra. \nNaturaly, he did both, and left a trud in the middle of the hallway while retreating to his hideout"]
    Gigi = [2017,
            "--- Gigi was once a regular-sized cat. \nOver the years however, she has been steadily inflating, like a furry baloon.",
            "--- Gigi definitively got the best of spanish genes, as she comes with a gougeous black and orange striped back, and a fluffy white belly.",
            "--- Gigi adores being adored, but it has to be in her own very specific way. \nShe's also fond of waking up the entire house for absolutely no reason.",
            "--- When we first went to see whether we wanted to adopt one Gigi's siblings, she quicly decided that she'd help us decide. \nShe stuck her arse out of the litter box and proceeded to shit diarrhea all over one of her siblings. \nWe picked the shitter, not the shitted."]
    Kiki = [2018,
            "--- Kiki is a small cat. She's not only naturaly small, she's also very slim, which makes her look a bit like a discombobulated rat.",
            "--- Kiki comes in void-form, earning her the nick-name Night Fury. \nThat's a bit confusing though, given her small dimensions and incomprehensible bad moods.",
            "--- Kiki is a princess, which is to say she'll slaughter you if you even look at her without her consent, \nbut she can also be the cuddliest creature when she feels like being spoiled.",
            "--- Its hard to pick a single moment to describe Kiki, seing as having a TV ruined, \njumping on random peoples' backs and taking antidepressive drugs are all normal occurences in the life of Kiki."]
    def year():
        while True:
                try:
                    year = int(input("What year is it?? \n"))
                except:
                    print("XXX Bro just write a full number its not that deep")
                else:    
                    if year < 2018:
                        print("XXX Yeah bro lets keep it realistic, shall we??")
                    elif year > 2110:
                        print("XXX Dude ur gonna be dead by then")
                    else:
                        return year
    def menu():
        print("---> Cat center \n --------- \n Please choose a car \n Mimi \n Uifi \n Gigi \n Kiki \n Exit \n ...")
        while True:
            cat = str.lower(input())
            if cat == "mimi" or cat == "uifi" or cat == "gigi" or cat == "kiki" or cat == "exit":
                return cat
            else:
                print("XXX Fr bro u cant spell ur cats' names???? >( \n Choose one of our cars \n Mimi \n Uifi \n Gigi \n Kiki \n Exit \n ...")
    def infomenu():
        while True:
                print("What would you like to seach about", selcat)
                print("1 - Age \n2 - Year of kidnap \n3 - The cat's owner \n4 - Body proportions \n5 - Colour \n6 - Personality traits \n7 - Best goofy moment \n8 - Back \n ...")
                info = input()
                if info == "1":
                    age()
                elif info == "2":
                    print("---", selcat, "was adoped in", car[0])  
                elif info == "3":
                    own()
                elif info == "4":
                    print(car[1])
                elif info == "5":
                    print(car[2])
                elif info == "6":
                    print(car[3])
                elif info == "7":
                    print(car[4])
                elif info == "8":
                    break
                else:
                    print("XXX Use the numbers given ffs")
    def age():
        age = cyear - car[0]
        if selcat == "mimi" and cyear >= 2024:
            print("--- Sadly, Mimi passed away in 2024, at 12 years of age. RIP Mimi, wherever you go, may food follow")
        else:
            print("---", selcat, "is", age, "years old")
    def own():
        if selcat == "uifi":
                print("--- Uifi, the God of everything, has no real owner. We are instead all owned by him.")
        else: 
            while True:
                ani = str.lower(input("Is it your birthday today???\n"))
                if ani == "yes":
                    print("--- Then its you, only for today tho >D")
                    break
                elif ani == "no":
                    print("--- Then its João ofc :3")
                    break
                else:
                    print("XXX Dont be gay, simple yes or no question (actually anwser yes or no)")
    print("----- This was made in python dont hate me <3 -----")
    cyear = year()
    while True:
        selcat = menu()
        if selcat == "mimi":
            car = Mimi
        elif selcat == "uifi":
            car = Uifi
        elif selcat == "gigi":
            car = Gigi
        elif selcat == "kiki":
            car = Kiki
        elif selcat == "exit":
            break
        infomenu()
    print("----- Happy bday byeeeeeeeeeeeeee -----")
beg()
#es gayf