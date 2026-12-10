# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define d = Character("Doll", kind=nvl, image="doll")
define h = Character("Hestia", kind=nvl, image="hestia")
define a = Character("Ambrus", kind=nvl, image="ambrus")
define narrator = nvl_narrator
define config.default_textshader = "dissolve:10"

init:
    $ config.font_replacement_map["LibreBaskerville-Regular.ttf", False, True] = ("LibreBaskerville-Italic.ttf", False, False)
    $ style.nvl_vbox.box_spacing = 16
    # $ renpy.add_layer("frame", above="screens")
    # heehee no thats fine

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
    show doll smal at right

    """
    He woke to the familiar outlines of his room. His right arm beneath him had gone dead from the pressure.

    He ran through a list that would become his day. Get up, clean up, something like breakfast, something like work. None seemed like a good enough reason to crawl out of bed.

    He closed his eyes again. Another list that would become his future if he didn’t: arm falls off, start to stink, go hungry, get evicted. He could give up on a lot to get what he wanted, if it came to that. Trouble was, he didn’t want to stay in bed either.

    He listened as the seconds ticked by.
    
    Was there something wrong with his clock? It seemed to him what was sometimes an eternity could pass by in a moment. 
    
    The more he focused, the further apart they grew, until another, steadier rhythm interrupted him.

    The doll was knocking on his door.
    """

    # This ends the game.

    return
