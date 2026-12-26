# The Lost Meridian of Aetheria
# Worlds: Aurelia Reach, Cinderfall, The Oakhaven Marshes, Ironroot, and The Kestrel Basin
# Starting area is Aurelia Reach
import shutil

width = shutil.get_terminal_size
print("=====The Lost Meridian of Aetheria=====\n\n\n")
print("Hello, adventurer! Welcome to Aurelia Reach. \n"
      "This is the last place in all of Aetheria that has been \n"
      "able to maintain peace during this time of great conflict. \n"
      "Truthfully, adventurer, you've come a a pivotal moment in \n"
      "the history of Aetheria. Aetheria needs a hero, and I have \n"
      "a feeling you might have what it takes.\n")

input("\n[Press Enter to continue]")

WORLD = {
    "citadel_town_square": {
       "name": "Citadel Town Square",
       "region": "Aurelia Reach",
       "desc": (
            "A bustling area filled with smells, sights, and sounds of all kinds.\n "
            "Here are several places to visit: a Shop to the South, a Tavern in \n" 
            "the Southwest, the Mage's Guild is to the West, there's a Blacksmith \n"
            "in the Northwest, the Keep is in the East, and to the Northeast \n"
            "you will find the main gate which leads to Aurelia Crossroads.\n\n"
       ),
       "exits": [
          "citadel_shop",
          "citadel_blacksmith",
          "citadel_keep",
          "citadel_mages_guild",
          "citadel_tavern",
          "citadel_main_gate",
       ],
    },
    "citadel_shop": {
       "name": "Citadel Shop",
       "region": "Aurelia Reach",
       "desc": (
          "All manner of smells fill the air. Goods are piled high and seem to fill \n",
          "every space imaginable. The shopkeeper whose attention has been taken by a \n",
          "strange small bauble eventually looks at you. At first, he seems suspicious \n",
          "of you, but quickly shifts to a apathetic expression and asks you what you want.",
       ),
       "exits": [
                 "citadel_town_square",
              ],
    },
    "citadel_blacksmith": {
           "name": "Citadel Blacksmith",
           "region": "Aurelia Reach",
           "description": (
              "A blacksmith shop.",
           ),
           "exits": [
                     "citadel_town_square",
                  ],
    },
    "citadel_keep": {
            "name": "Citadel Keep",
            "region": "Aurelia Reach",
            "description": (
               "A keep.",
            ),
            "exits": [
               "citadel_town_square",
                    ],
    },
    "citadel_mages_guild": {
            "name": "Citadel Mages Guild",
            "region": "Aurelia Reach",
            "description": (
               "A guild for mages.",
            ),
            "exits": [
               "citadel_town_square",
                    ],
    },
    "citadel_tavern": {
            "name": "Citadel Tavern",
            "region": "Aurelia Reach",
            "description": (
               "A tavern.",
            ),
            "exits": [
               "citadel_town_square",
                    ],
    },
    "citadel_main_gate": {
            "name": "Citadel Main Gate",
            "region": "Aurelia Reach",
            "description": (
               "A gate.",
            ),
            "exits": [
               "aurelia_crossroads"
               "citadel_town_square",
                    ],
    },
    "aurelia_crossroads": {
        "name": "Aurelia Crossroads",
        "region": "Aurelia Reach",
        "desc": (
            "A sunlit stone marker stands where four worn roads meet.\n",
            "Dust rises toward the north, a dark mist hovers in the east,\n",
            "and a low droning hum vibrates from the west. You see faint\n",
            "symbols on the marker. When you look closer you see:\n",
            " North: Cinderfall Gate\n",
            " East: Oakhaven Edge\n",
            " South: Ironroot Shaft\n",
            " South West: The Citadel\n",
            " West: Kestrel Overlook",
        ),
        "exits": {
            "cinderfall_gate",
            "oakhaven_edge",
            "ironroot_shaft",
            "kestrel_overlook",
            "the_citadel",
        },
        "items": ["tattered map"],
    },
    "cinderfall_gate": {
        "name": "Ashgate Pass",
        "region": "Cinderfall",
        "desc": (
            "The air turns warm and smells of sulfur. Blackened watchtowers "
            "frame the trail deeper into Cinderfall."
        ),
        "exits": {
            "cinderfall_approach",
            "aurelia_crossroads",
        },
        "items": [],
    },
    "oakhaven_edge": {
        "name": "Mossbank Causeway",
        "region": "The Oakhaven Marshes",
        "desc": (
            "Weathered boardwalks sink into dark water and reeds. "
            "Bullfrogs echo somewhere out in the fog."
        ),
        "exits": {
            "aurelia_crossroads",
        },
        "items": ["lantern"],
    },
    "ironroot_shaft": {
        "name": "Conduit Entry",
        "region": "Ironroot",
        "desc": (
            "Rusted bulkhead doors stand ajar beneath a tangle of thick iron roots "
            "and humming cables."
        ),
        "exits": {
            "aurelia_crossroads",
        },
        "items": [],
    },
    "kestrel_overlook": {
        "name": "Windward Ridge",
        "region": "The Kestrel Basin",
        "desc": (
            "A steep drop opens onto a sweeping canyon floor where shadows of "
            "circling birds drift across dry grass."
        ),
        "exits": {
            "aurelia_crossroads",
        },
        "items": [],
    },
}

citadel_location_lore = {
    "The Citadel of Aurelia Reach is the fortified capital of Aurelia Reach.\n": (
        "During The Great War, survivors fled their homes to seek shelter behind its walls.\n"
        "Held by the Citadel Guard, the retreating Aurelian Legions, and the King's Praetorian Guard,\n"
        "the city survived—though it has been called 'The Citadel' for so long that none still live \n"
        "who know its true name, which has since faded from memory.\n\n"
        ),
}

print("You are in the town square in the Citadel of Aurelia Reach.\n"
      "I'm Gregg the Garlic Farmer and I'm happy to welcome you!\n"),

def ask_name():
   name = input("Tell me, adventurer, what is your name?\n").strip()
   if name:
      print()
      print( name + ", that name seems to have a touch of destiny about it.\n\n")
      
      return name
   elif name == "":
    print("Surely you have a name...\n")
    return ask_name()

player_name = ask_name()

valid_classes = ["ranger", "knight", "archer", "mage", "warlock"]

while True:
  choice = input("Tell me, " + player_name + ", what kind of an adventurer are you? A Ranger, a Knight, an Archer, a Mage, or a Warlock\n\n\n").strip().lower()
  
  if choice in valid_classes:
    player_class = choice
    break
  else:
   print("I'm sorry adventurer, I didn't catch that. Did you say Ranger, Knight, Archer, Mage, or Warlock?")

if player_class == "ranger":
    print()
    print("Ah yes, I sensed the quiet confidence of an experienced Ranger in you when you showed up.")
    # Ranger Class logic goes here
elif player_class == "knight":
    print()
    print("I'm not sure I really had to ask, it's hard to diguise the noble pride of a Knight...the suit of armor also gives it away as well.")
    # Knight Class logic goes here
elif player_class == "archer":
    print()
    print("The keen eye and steady hand of an archer could be useful tools here in Alderion.")
    # Archer Class logic goes here
elif player_class == "mage":
    print()
    print("As if the robe and staff weren't enough, the aura of a powerful mage cannot be disguised.")
    # Wizard Class logic goes here
elif player_class == "warlock":
    print()
    print("Normally we are skeptical of Warlocks such as yourself, but in these trying times we need all the help we can get.")
    # Warlock Class logic goes here

input("\n[Press Enter to continue]\n")

print("Here in town I run the shop.\n"
      + player_name +", We have my Shop to the south, the Tavern is in the southwest.\n"
      "You'll find the Mages Guild west of here. The northeast corner is where you will\n"
      "find the Blacksmith. The Keep is to the west and next to it in the northwest is\n"
      "where the Main Gate is. That's the only way in and out of the city and will take\n"
      "you to Aurelia Crossroads.\n\n\n"),

player = {
   "name": player_name,
   "class": player_class,
   "location": "citadel_town_square",
}

while True:
     #pull current room dictionary
    current_room = WORLD[player["location"]]
    print(f"\n== {current_room['name']} ==")
    print()
    print(current_room["desc"])

    #show exits as numbered list
    exits = current_room["exits"]
    print("Tell me, " + player_name + ", where would you like to go?\n\n")
    for i, dest_key in enumerate(exits, start=1):
        print(f" {i}. {WORLD[dest_key]['name']}")

    #get player choice and map to room key
    raw = input("\nEnter a number or 'q' to quit: ").strip().lower()
    if raw == "q":
        break
    if not raw.isdigit() or not (1 <= int(raw) <= len(exits)):
        print("Pick one of the listed numbers.")
        continue

    choice_index = int(raw) - 1
    next_room_key = exits[choice_index]

    #move player
    player["location"] = next_room_key