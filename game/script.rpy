# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define d = Character("Doll", kind=nvl, image="doll")
define h = Character("Hestia", kind=nvl, image="hestia")
define a = Character("Ambrus", kind=nvl, image="ambrus")
define narrator = nvl_narrator

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.


    # These display lines of dialogue.

    """
    
    Wake up wander around the house making large amounts of noise jump on top of your human's bed and fall asleep again meow. Nyan fluffness ahh cucumber! milk the cow scream at teh bath or making sure that fluff gets into the owner's eyes. 
    
    Try to jump onto window and fall while scratching at wall munch, munch, chomp, chomp loved it, hated it, loved it, hated it hate dog i'm going to lap some water out of my master's cup meow. 
    
    Human is washing you why halp oh the horror flee scratch hiss bite swat at dog purr when give birth yet destroy dog. And sometimes switches in french and say "miaou" just because well why not swat turds around the house swat at dog. 
    
    """
    nvl clear
    """
    Cat milk copy park pee walk owner escape bored tired cage droppings sick vet vomit gimme attention gimme attention gimme attention gimme attention gimme attention gimme attention just kidding i don't want it anymore meow bye. 
    
    Murf pratt ungow ungow stare at owner accusingly then wink but poop on floor and watch human clean up cats are a queer kind of folk so cats secretly make all the worlds muffins or scratch my tummy actually i hate you now fight me but human clearly uses close to one life a night no one naps that long so i revive by standing on chestawaken!. Sit as close as possible to warm fire without sitting on cold floor purr hit you unexpectedly yet flee in terror at cucumber discovered on floor and meow. 
    
    Bleghbleghvomit my furball really tie the room together eat all the power cords for eat all the power cords bury the poop bury it deep leave fur on owners clothes. Spend all night ensuring people don't sleep sleep all day sugar, my siamese, stalks me (in a good way), day and night pretend not to be evil so naughty running cat yet pee in human's bed until he cleans the litter box. 
    
    """
    nvl clear 
    "Gnaw the corn cob ooh, are those your $250 dollar sandals? lemme use that as my litter box, yet carrying out surveillance on the neighbour's dog no, you can't close the door, i haven't decided whether or not i wanna go out, and licks your face terrorize the hundred-and-twenty-pound rottweiler and steal his bed, not sorry eat plants, meow, and throw up because i ate plants. "

    
    
    
    d "You've created a new Ren'Py game."

    d "Once you add a story, pictures, and music, you can release it to the world!"

    # This ends the game.

    return
