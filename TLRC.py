#202616536

import random

def main():
    # INSTRUCTIONS PART INCLUDING STORY (NOT YET ADDED)
    
    input("Press any key to start.")


    # --------- BASE INFO 
    player_sprites = {"W": "▲",
                      "A": "◀",
                      "S": "▼",
                    "D": "▶"}
    anxiety = 10
    moves = 0
    time = "2:00"
    items = []
    curr_effects = {"see_chord" : False,
                    "see_tumbler" : False,
                    "1st_item" : False,
                    "2nd_item" : False,
                    "3rd_item" : False,}
    location = {
         "coordinate" : (2, 0),
         "current_tile" : "",
         "nearby_tiles" : [],
         "active_status" : []
    }

    # Accumulated Player Info
    player_info = {
        "player_sprites" : player_sprites,
        "anxiety" : anxiety,
        "moves" : moves,
        "items" : items,
        "curr_effects" : curr_effects,
        "location" : location
    }

    # --------- INITIAL HUD
    # Top Bar
    # Map
    # Action Bar
    update_details(player_info)
    move = input("Move: ")

def update_details(player_info):
    anxiety = player_info["anxiety"]
    moves = player_info["moves"]
    items = player_info["items"]
    curr_effects = player_info["curr_effects"]
    location = player_info["location"]

    # Update the details in the lounge map
    # Update anxiety bar
    anxiety_bar = "▓" * (anxiety // 10) + "░" * (10 - anxiety // 10)
    anxiety_str = f"ANXIETY: {anxiety_bar} {anxiety}%"

    #update time
    current_time = moves * 0.5  # Assuming each move takes 30 seconds
    mins = int(current_time // 60)
    hrs = 0
    if mins > 60:
        mins = mins % 60
        hrs += 1
    time_str = f"TIME: {2+hrs}:{mins:02d} PM"

    # Break Down Movement
    move_set = move.split(",")
    if len(move_set) > 1:
         pass

    if "glasses" in items:
        curr_effects["see_tumbler"] = True
    if "glasses+" in items:
            curr_effects["see_chord"] = True

    map_loader(anxiety_str, time_str, items, move_set, location, curr_effects)

def map_generator():
     # Generate the map layout and return it as a string
    RED = "\033[31m"
    GREEN = "\033[32m"
    RESET = "\033[0m"

    # Furniture and objects
    table = "[===]"
    chord = "╾────╼"
    tumbler = "◌"
    glasses = "👓︎"
    glasses_plus = "⚯"
    card = "🂠"
    empty_row = "║                                   ║"

    lounge_area = f"""
    ║  TLRC LOUNGE                      ║
    ║                                   ║
    ║  ┌──────┐ ┌──────┐ ┌──────┐ ┌───┐ ║
    ║  │ ═{RED}▼{RESET}═  │ │ ═oo═ │ │ ═ooo │ │ o═│ ║
    ║  └──────┘ └──────┘ └──────┘ └───┘ ║
    """
    main_area = f"""
    {table_row_generator()}
    """
    

def table_row_generator(): # 7 tiles, 4 tables, 1 chord, 1 tumbler, 1 exit
    table = "[===]"
    chord = "╾────╼"
    tumbler = "◌"
    empty_row = "║                                   ║"
    people_placeholder = "*"
    people = ["♀", "♂"]

    for i in range(4):
        row = []
    # Empty Row
        row.append(empty_row)
    # Table Row
        table_loc = []
        people_loc = []
        while len(table_loc) < 4:
            loc = random.randint(0,6)
            if loc not in table_loc:
                table_loc.append(loc)
        table_row = ["air"] * 7
        people_row = ["air"] * 7
        for loc in table_loc:
            table_row[loc] = table
            people_row[loc] = f"{people_placeholder * random.randint(1, 5):^5}"
            # Missing convert people to their gender symbols        
        row.append()

    # People Row
    pass



def map_loader(anxiety_str, time_str, items, move_set, location, curr_effects):
    RED = "\033[31m"
    GREEN = "\033[32m"
    RESET = "\033[0m"
    map = f"""
    ╔═════════════════════════════════════════════════════════════╗
    ║{anxiety_str:^40}{time_str:^20} ║
    ╠═════════════════════════════════════════════════════════════╝
    ║ ITEMS: {', '.join(items):<53}║
    ╠═════════════════════════════════════════════════════════════╝
    {map_generator()}    
    ╠════════════════════════════════════════════════════════════╗
    ║ Direction: [W] Up [A] Left [S] Down [D] Right              ║
    ║              ---- Separate with comma ----                 ║
    ║ Move set: (optional)                                       ║
    ║ [1] 1st Item [2] 2nd Item [3] 3rd Item [Q] Excuse [E] Slow ║
    ╠════════════════════════════════════════════════════════════╣
    ║"""
    print(map, end="")

main()