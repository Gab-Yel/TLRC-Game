#202616536

def main():
    # INSTRUCTIONS
    
    input("Press any key to start.")

    # --------- STATUS BAR 
    # Variables
    anxiety = 0
    moves = 0
    time = "2:00"
    items = []
    curr_effects = {"see_chord" : False,
                    "see_tumbler" : False,
                    "1st_item" : False,
                    "2nd_item" : False,
                    "3rd_item" : False,}

    # MOVE
    curr_status = []
    curr_tile = ""
    nearby_tiles = []

    # --------- MAP
    # BASE
    tlrc_lounge = """
    ╔══════════════════════════════════════════════════════════════╗
    ║  SOCIAL ANXIETY: ▓░░░░░░░░░░ 10%            TIME: 2:00 PM    ║
    ╠═══════════════════════════════════╦══════════════════════════╣
    ║  TLRC LOUNGE               [o]-[o]║  INVENTORY               ║
    ║                                   ║                          ║
    ║  ┌──────┐ ┌──────┐ ┌──────┐ ┌───┐ ║                          ║
    ║  │ ═☼═  │ │ ═oo═ │ │ ═ooo │ │ o═│ ║                          ║
    ║  └──▲───┘ └──────┘ └──────┘ └───┘ ║                          ║
    ║    YOU                            ║  ───────────────────     ║
    ║             o  o  o     o  o      ║  MAP LEGEND              ║
    ║ * *▓▓▓▓▓▓▓▓▓▓▓▓═════▓▓▓▓▓▓════╗   ║  ☼ / o   You / People    ║
    ║                               ╚═══║  ▓▓▓▓▓▓  Table           ║
    ║       o  o oo  o  o       oooo   o║  ┌───┐   Sofa            ║
    ║══════▓▓▓▓▓▓*▓▓▓▓▓▓ ▓▓▓▓▓▓ [oo]   o║  *       Tumbler         ║
    ║                                   ║  ═╗      Ext. Cord       ║
    ║          o     o  o  o            ║  ▒▒▒▒    Doorway         ║
    ║▓▓▓▓*▓▓▓▓▓▓▓▓▓▓*[=]▓▓▓▓▓▓═▓▓▓▓▓▓ * ║                          ║
    ║                              ╚════║  ───────────────────     ║
    ║       o  o  o  o  o  o            ║  STATUS                  ║
    ║    ▓▓▓▓▓▓*▓▓▓▓▓▓*▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓**║  - Seated on sofa        ║
    ║                                   ║                          ║
    ║               ▒▒▒▒                ║                          ║
    ╠══════════════════════════════════════════════════════════════╣
    ║   Direction: [W] Up [A] Left [S] Down [D] Right              ║
    ║                    (Separate with comma)                     ║
    ║   Move set: (optional)                                       ║
    ║   [1] 1st Item [2] 2nd Item [3] 3rd Item [Q] Excuse [E] Slow ║
    ╠══════════════════════════════════════════════════════════════╣
    ║   Move:
    ╚══════════════════════════════════════════════════════════════╝
    """
    move = input("Move: ")

def update_details(anxiety, moves, items, move, curr_effects):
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