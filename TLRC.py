#202616536

def main():
    # INSTRUCTIONS
    
    input("Press any key to start.")

    # --------- BASE INFO 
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

    # --------- MAP
    # BASE
    update_details(anxiety, moves, items, "", curr_effects, location)
    move = input("Move: ")


def update_details(anxiety, moves, items, move, curr_effects, location):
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

def map_loader(anxiety_str, time_str, items, move_set, location, curr_effects):
    map = f"""
    ╔═════════════════════════════════════════════════════════════╗
    ║{anxiety_str:^40}{time_str:^20} ║
    ╠═════════════════════════════════════════════════════════════╝
    ║ ITEMS: {', '.join(items):<53}║
    ╠═══════════════════════════════════╦═════════════════════════╝
    ║  TLRC LOUNGE               [o]-[o]║
    ║                                   ║
    ║  ┌──────┐ ┌──────┐ ┌──────┐ ┌───┐ ║
    ║  │ ═=═  │ │ ═oo═ │ │ ═ooo │ │ o═│ ║
    ║  └──────┘ └──────┘ └──────┘ └───┘ ║
    ║    ☼ < YOU                        ║
    ║             o  o  o     o  o      ║
    ║ * *▓▓▓▓▓▓▓▓▓▓▓▓═════▓▓▓▓▓▓════╗   ║
    ║                               ╚═══║
    ║       o  o oo  o  o       oooo   o║
    ║══════▓▓▓▓▓▓*▓▓▓▓▓▓ ▓▓▓▓▓▓ [oo]   o║
    ║                                   ║
    ║          o     o  o  o            ║
    ║▓▓▓▓*▓▓▓▓▓▓▓▓▓▓*[=]▓▓▓▓▓▓═▓▓▓▓▓▓ * ║
    ║                              ╚════║
    ║       o  o  o  o  o  o            ║
    ║    ▓▓▓▓▓▓*▓▓▓▓▓▓*▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓**║
    ║                                   ║
    ║               ▒▒▒▒                ║
    ╠════════════════════════════════════════════════════════════╗
    ║ Direction: [W] Up [A] Left [S] Down [D] Right              ║
    ║                  (Separate with comma)                     ║
    ║ Move set: (optional)                                       ║
    ║ [1] 1st Item [2] 2nd Item [3] 3rd Item [Q] Excuse [E] Slow ║
    ╠════════════════════════════════════════════════════════════╣
    ║"""
    print(map, end="")

main()