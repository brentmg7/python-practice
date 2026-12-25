# The Lost Meridian of Alderion
# Worlds: Aurelia Reach, Cinderfall, The Oakhaven Marshes, Ironroot, and The Kestrel Basin
# Starting area is Aurelia Reach
import shutil

width = shutil.get_terminal_size
print("=====The Lost Meridian of Alderion=====\n\n\n")
print("Hello, adventurer! Welcome to Aurelia Reach. \n"
      "This is the last place in all of Alderion that has been \n"
      "able to maintain peace during this time of great conflict. \n"
      "Truthfully, adventurer, you've come a a pivotal moment in \n"
      "the history of Alderion. Alderion needs a hero, and I have \n"
      "a feeling you might have what it takes.\n")

WORLD = {
    "citadel_town_square":{
       "name": "Citadel Town Square",
       "region": "Aurelia Reach",
       "decription": (
            "A bustling area filled with smells, sights, and sounds of all kinds. "
            "In here are several places to visit: a Shop to the South, a Tavern in \n" 
            "the Southwest, the Mage's Guild is to the West, there's a Blacksmith \n"
            "in the Northwest, the Keep is in the Northeast, and to the Southeast \n"
            "you will find the main gate which leads to Aurelia Crossroads."
       )
    }
    "aurelia_crossroads": {
        "name": "Aurelia Crossroads",
        "region": "Aurelia Reach",
        "description": (
            "A sunlit stone marker stands where four worn roads meet. "
            "Dust rises toward the north, a dark mist hovers in the east, "
            "and a low droning hum vibrates from the west."
        ),
        "exits": {
            "north": "cinderfall_gate",
            "east": "oakhaven_edge",
            "west": "ironroot_shaft",
            "south": "kestrel_overlook",
        },
        "items": ["tattered map"],
    },
    "cinderfall_gate": {
        "name": "Ashgate Pass",
        "region": "Cinderfall",
        "description": (
            "The air turns warm and smells of sulfur. Blackened watchtowers "
            "frame the trail deeper into Cinderfall."
        ),
        "exits": {
            "south": "aurelia_crossroads",
        },
        "items": [],
    },
    "oakhaven_edge": {
        "name": "Mossbank Causeway",
        "region": "The Oakhaven Marshes",
        "description": (
            "Weathered boardwalks sink into dark water and reeds. "
            "Bullfrogs echo somewhere out in the fog."
        ),
        "exits": {
            "west": "aurelia_crossroads",
        },
        "items": ["lantern"],
    },
    "ironroot_shaft": {
        "name": "Conduit Entry",
        "region": "Ironroot",
        "description": (
            "Rusted bulkhead doors stand ajar beneath a tangle of thick iron roots "
            "and humming cables."
        ),
        "exits": {
            "east": "aurelia_crossroads",
        },
        "items": [],
    },
    "kestrel_overlook": {
        "name": "Windward Ridge",
        "region": "The Kestrel Basin",
        "description": (
            "A steep drop opens onto a sweeping canyon floor where shadows of "
            "circling birds drift across dry grass."
        ),
        "exits": {
            "north": "aurelia_crossroads",
        },
        "items": [],
    },
}

current_location = "The Town Square of The Citadel of Aurelia Reach"

citadel_location_lore = {
    "The Citadel of Aurelia Reach is the fortified capital of Aurelia Reach.\n": (
        "During The Great War, survivors fled their homes to seek shelter behind its walls.\n"
        "Held by the Citadel Guard, the retreating Aurelia Legions, and the King's Praetorian Guard.\n"
        "The city survived—though it has been called 'The Citadel' for so long that none still live who know its true name, which has since faded from memory.\n\n"
    )
}

print(f"You are in {current_location}. I'm Gregg the Garlic Farmer and I'm happy to welcome you!\n")

def ask_name():
   name = input("Tell me, adventurer, what is your name?\n").strip()
   if name:
      print( name + ", that name seems to have a touch of destiny about it.\n\n")
      
      return name
   elif name == "":
    print("Surely you have a name...\n")
    return ask_name()

player_name = ask_name()

valid_classes = ["ranger", "knight", "archer", "mage", "warlock"]

while True:
  choice = input("Tell me, " + player_name + ", what kind of an adventurer are you? A Ranger, a Knight, an Archer, a Mage, or a Warlock\n").strip().lower()
  
  if choice in valid_classes:
    player_class = choice
    break
  else:
   print("I'm sorry adventurer, I didn't catch that. Did you say Ranger, Knight, Archer, Mage, or Warlock?")

if player_class == "ranger":
    print("Ah yes, I sensed the quiet confidence of an experienced Ranger in you when you showed up.")
    # Ranger Class logic goes here
elif player_class == "knight":
    print("I'm not sure I really had to ask, it's hard to diguise the noble pride of a Knight...the suit of armor also gives it away as well.")
    # Knight Class logic goes here
elif player_class == "archer":
    print("The keen eye and steady hand of an archer could be useful tools here in Alderion.")
    # Archer Class logic goes here
elif player_class == "mage":
    print("As if the robe and staff weren't enough, the aura of a powerful mage cannot be disguised.")
    # Wizard Class logic goes here
elif player_class == "warlock":
    print("Normally we are skeptical of Warlocks such as yourself, but in these trying times we need all the help we can get.")
    # Warlock Class logic goes here

print("Here in town I run the shop.")