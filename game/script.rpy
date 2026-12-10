# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define m = Character("Mr Mathew", color= "#4d5df0", )
define p = Character("Poppy", color= "#db5e94")


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg school

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    "You are in a school in London in an A level Economics class."

    #show mat normal

    # These display lines of dialogue.
    scene bg classroom with dissolve

    show mat normal

    m "Hey! Are you the new exchange student?"

    m "Apparently you are meant to be the best student from your school!"

    m "Lets see if you can compete here!"
    
    menu:

        "Yes":
            jump cancompete_yes

        "No, I am a sore loser":
            show mat bad
            jump loser

label cancompete_yes:
    m "MWAHAHAHAHAHA, I thought so too"
    jump cancompete_done



label cancompete_done:
    hide mat normal
    show poppy normal
    p "Hey, hey, hey!"
    p "Lets be friends, but don't embarrass me..."
    p "I heard that you are crazy good at Economics"

    menu:

        "Yea, thats me!":
            jump overConfident
        "I think I am good":
            jump so_so
        "Nah, wrong person":
            p "Be more confident next time"
            jump loser

        
label overConfident:
    p "damn, someone is proud."
    jump question_1

label so_so:
    p "Well we will find out now!!"
    jump question_1

label question_1:
    p "The lesson is starting"
    show poppy normal at right
    "poppy turns away to talk to someone better"
    hide poppy normal
    m "POP QUIZ!"
    m "If you get more than 3 answers wrong, then..."
    "You think hard trying to recall all of your economics memory"
    show mat  bad
    m "What is the basic economic problem?"
    $ count = int(0)
            
    menu:
        "People have too many wants":
            jump incorrect1
        "Resources are scarse":
            jump incorrect1
        "Resources are scarse due to unlimited wants":
            jump correct1
        "Resources are scarse due to unlimited demand":
            m "Remember its wants not demands"
            jump incorrect1
        "Labour are scarse due to unlimited wants":
            jump incorrect1
        "Labour are scarse":
            jump incorrect1
        "Not enough money":
            jump incorrect1
        "Not enough land":
            jump incorrect1
        "All of the above":
            jump incorrect1
                
label correct1:
    $ count = (count + 1)
    show mat normal
    m "Woah! Look at you go!"
    jump question_2

label incorrect1:
    show mat  badder
    $ count = (count - 1)
    m "I will let that slide"
    p "Ouch, hurt my ego on your behalf"
    p "The answer was that resources are scarse due to unlimited wants"
    jump question_2
        
label question_2:
    show mat normal
    m "What is oppurtunity cost?"
    menu:
        "Next best alternative forgone":
            jump correct2
        "Next best alternative":
            m "Remember the forgone!"
            jump correct2
        "Alternative missed due to picking another":
            m "To make this more specified, call it the next best alternative forgone"
            jump correct2
        "Cost of picking an oppurtunity":
            m "Ahh, remember the alternative of the oppurtunity picked's cost"
            jump incorrect2
        "Money spent on getting the oppurtunity":
            m "I won't even try with you"
            p "Huh. Where is that coming from, its the next best alternative forgone"
            jump incorrect2
        "Cost of losing the alternative":
            m "I will let you off with that, won't get you the marks"
            jump correct2

label correct2:
    p "Don't worry, its only going to get harder"
    m "It won't if you are already a pro at economics!"
    $ count = count + 1
    jump question_3

label incorrect2:
    p "Ah, learn the definitions!"
    m "Come on!! Try harder"
    $ count = count - 1
    jump question_3

label question_3:
    m "What are all of the factors of production?"
    menu:
        "Capital":
            jump incorrect3
        "Enterprise":
            jump incorrect3
        "Land":
            jump incorrect3
        "Labour":
            jump incorrect3
        "All of the above":
            jump correct3

label correct3:
    p "It would have been hilarious if you got it wrong!"
    $ count = count + 1
    jump question_4

label incorrect3:
    p "ITS ALL OF THE ABOVE"
    m "And you say you are the best... HAHAHAHAHA"
    $ count = count- 1
    jump question_4

label question_4:
    p "Psst! The questions will get harder now! Also we have been keeping track of your score, try to get as close to 10 as possible!"
    m "What happens to demand when the price of a normal good decreases, assuming other factors remain constant?"

    menu:
        "Demand decreases":
            jump incorrect4
        "Supply increases":
            jump incorrect4
        "Demand expands":
            jump correct4
        "Demand contracts":
            jump incorrect4
        "Supply contracts":
            jump incorrect4
        "Demand increases":
            m "I see where you are coming from but... demand contracts"
            jump incorrect4

label incorrect4:
    p "Yea we really did throw you into the deep end there!"
    $ count = count - 1
    jump question_5

label correct4:
    p "Phew, I would have been kinda disappointed if you didn't get it correct"
    $ count = count + 1
    jump question_5

label question_5:
    m "What is inflation?"
    menu:
        "A general increase in the price level of goods and services over time.":
            p "You silly goose"
            jump incorrect5
        "A decrease in the amount of money in circulation":
            jump correct5
        "Decrease in unemployment":
            jump incorrect5
        "Increase in cost of production":
            jump incorrect5
        "Increase in value of money":
            jump incorrect5

label incorrect5:
    p "Well we did say it was hard"
    $ count = count - 1
    jump question_6

label correct5:
    m "Niceee! Lets hope it wasn't a guess"
    jump question_6

label question_6:
    m "Which of the following is most likely to cause an increase in the supply of production"
    menu:
        "Increase in production cost":
            jump correct6
        "A decrease in the number of producers":
            jump incorrect6
        "An increase in tax on production":
            jump incorrect6
        "Improved production technology":
            jump incorrect6
        "An increase in wage":
            jump incorrect6

label correct6:
    m "Oh yea! You got it!"
    $ count = count + 1
    jump question_7

label incorrect6:
    p "Happens to the best of us I guess"
    $ count = count - 1

label question7:
    m ""

label incorrect7:
    m ""
    $ count = count - 1
    jump question8

label correct7:
    p ""
    $ count = count + 1
    jump question8

label question8:
    m ""

label incorrect8:
    m ""
    $ count = count - 1
    jump question9

label correct8:
    p ""
    $ count = count + 1
    jump question9

label question9:
    m ""

label incorrect9:
    m ""
    $ count = count - 1
    jump question10

label correct9:
    p ""
    $ count = count + 1
    jump question10

label question10:
    m ""

label incorrect10:
    m ""
    $ count = count - 1
    jump over

label correct10:
    p ""
    $ count = count + 1
    jump over

label over:
    p "You got a score of [count]!"
    m "Yay! You really are the best at economics, well fairly good!"
    return