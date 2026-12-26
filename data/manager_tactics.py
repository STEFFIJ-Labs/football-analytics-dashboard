# File: data/manager_tactics.py

MANAGERS_PLAYBOOK = {
    # =========================================================================
    # PEP GUARDIOLA (MANCHESTER CITY)
    # =========================================================================
    "Guardiola - 3-2-4-1 (Inverted Fullback)": {
        "tactical_concept": "Transformation from a 4-2-3-1 into a 3-2-4-1. The Inverted Fullback joins the pivot, while the rest of the defense shifts to form a back three.",
        "roles": {
            "GK": {"start_pos": (5, 40), "end_pos": (12, 40), "full_name": "Sweeper Keeper", "start_description": "Starts deep.", "end_description": "Pushes up during build-up."},
            "LCB": {"start_pos": (20, 20), "end_pos": (30, 25), "full_name": "Left Center-Back", "start_description": "Defends the left-center channel.", "end_description": "Shifts centrally to become the left-sided player in a back three."},
            "CB": {"start_pos": (18, 40), "end_pos": (28, 40), "full_name": "Central Defender", "start_description": "Anchors the defensive line.", "end_description": "Steps up slightly to compress space."},
            "RCB": {"start_pos": (20, 60), "end_pos": (30, 55), "full_name": "Right Center-Back", "start_description": "Defends the right-center channel.", "end_description": "Tucks inside to form the back three."},
            "IFB": {"start_pos": (25, 15), "end_pos": (45, 30), "full_name": "Inverted Fullback (Left)", "start_description": "Defends wide as a traditional left-back.", "end_description": "Moves inside next to the CDM to form a double pivot (3-2 shape)."},
            "CDM": {"start_pos": (40, 50), "end_pos": (45, 50), "full_name": "Deep-Lying Playmaker", "start_description": "Lone pivot out of possession.", "end_description": "Supported by the IFB to control transitions."},
            "LAM": {"start_pos": (70, 25), "end_pos": (85, 25), "full_name": "Left Attacking Midfielder", "start_description": "Sits deeper to help defensively.", "end_description": "Pushes aggressively into the half-space."},
            "RAM": {"start_pos": (70, 55), "end_pos": (85, 55), "full_name": "Right Attacking Midfielder", "start_description": "Sits deeper to help defensively.", "end_description": "Pushes high to provide key passes."},
            "LW": {"start_pos": (85, 10), "end_pos": (95, 15), "full_name": "Left Winger", "start_description": "Tracks back.", "end_description": "Holds the width high up the pitch."},
            "RW": {"start_pos": (85, 70), "end_pos": (95, 65), "full_name": "Right Winger", "start_description": "Tracks back.", "end_description": "Holds the width on the right."},
            "ST": {"start_pos": (100, 40), "end_pos": (105, 40), "full_name": "Target Forward", "start_description": "Waits centrally.", "end_description": "Pins the opposition center-backs deep."}
        }
    },
    "Guardiola - 3-2-2-3 (Center-Back into Midfield)": {
        "tactical_concept": "The 2023 Champions League winning tactic. Instead of a fullback, a Central Defender (the 'John Stones role') steps into midfield to form a box with the attacking midfielders.",
        "roles": {
            "GK": {"start_pos": (5, 40), "end_pos": (15, 40), "full_name": "Sweeper Keeper", "start_description": "Goalkeeper in a back four.", "end_description": "Acts as a primary distributor."},
            "LB": {"start_pos": (20, 15), "end_pos": (30, 25), "full_name": "Left Back (Ake role)", "start_description": "Defends the wide left channel.", "end_description": "Tucks in to become the Left Center-Back in a 3-man defense."},
            "LCB": {"start_pos": (20, 30), "end_pos": (28, 40), "full_name": "Center Back (Dias role)", "start_description": "Left-sided central defender.", "end_description": "Shifts to the center of the back three."},
            "RCB": {"start_pos": (20, 50), "end_pos": (45, 35), "full_name": "Stepping Center-Back (Stones role)", "start_description": "Right-sided central defender.", "end_description": "Moves dramatically forward into midfield to form a double pivot with the CDM."},
            "RB": {"start_pos": (20, 65), "end_pos": (30, 55), "full_name": "Right Back (Walker role)", "start_description": "Defends the wide right channel.", "end_description": "Tucks in to become the Right Center-Back."},
            "CDM": {"start_pos": (40, 40), "end_pos": (45, 45), "full_name": "Holding Midfielder (Rodri role)", "start_description": "Lone 6 shielding the defense.", "end_description": "Joined by the stepping CB to dominate the center."},
            "LAM": {"start_pos": (65, 25), "end_pos": (80, 30), "full_name": "Attacking Midfielder", "start_description": "Left central midfielder.", "end_description": "Pushes up to form the top of the midfield box."},
            "RAM": {"start_pos": (65, 55), "end_pos": (80, 50), "full_name": "Attacking Midfielder (KDB role)", "start_description": "Right central midfielder.", "end_description": "Operates high in the right half-space."},
            "LW": {"start_pos": (80, 10), "end_pos": (95, 10), "full_name": "Left Winger (Grealish role)", "start_description": "Provides defensive cover wide.", "end_description": "Hugs the touchline to stretch the opponent's block."},
            "RW": {"start_pos": (80, 70), "end_pos": (95, 70), "full_name": "Right Winger (Silva role)", "start_description": "Provides defensive cover wide.", "end_description": "Hugs the touchline on the right."},
            "ST": {"start_pos": (100, 40), "end_pos": (105, 40), "full_name": "Striker (Haaland role)", "start_description": "Leads the press.", "end_description": "Occupies both opposition center-backs."}
        }
    },
    "Guardiola - 4-3-3 (False 9)": {
        "tactical_concept": "The classic setup to create central overloads. The striker drops deep into midfield, pulling defenders out of position, allowing the wingers to cut inside and score.",
        "roles": {
            "GK": {"start_pos": (5, 40), "end_pos": (10, 40), "full_name": "Sweeper Keeper", "start_description": "Standard positioning.", "end_description": "High positioning."},
            "LB": {"start_pos": (20, 15), "end_pos": (50, 10), "full_name": "Attacking Fullback", "start_description": "In defensive line.", "end_description": "Pushes very high up the flank to provide width."},
            "CB1": {"start_pos": (20, 33), "end_pos": (35, 33), "full_name": "Center Back", "start_description": "Defensive line.", "end_description": "Pushes up to halfway line."},
            "CB2": {"start_pos": (20, 47), "end_pos": (35, 47), "full_name": "Center Back", "start_description": "Defensive line.", "end_description": "Pushes up to halfway line."},
            "RB": {"start_pos": (20, 65), "end_pos": (50, 70), "full_name": "Attacking Fullback", "start_description": "In defensive line.", "end_description": "Pushes very high up the flank to provide width."},
            "CDM": {"start_pos": (40, 40), "end_pos": (50, 40), "full_name": "Pivot", "start_description": "Shields defense.", "end_description": "Distributes from the center circle."},
            "LCM": {"start_pos": (60, 25), "end_pos": (75, 25), "full_name": "Central Midfielder", "start_description": "Midfield block.", "end_description": "Pushes into the half-space."},
            "RCM": {"start_pos": (60, 55), "end_pos": (75, 55), "full_name": "Central Midfielder", "start_description": "Midfield block.", "end_description": "Pushes into the half-space."},
            "LW": {"start_pos": (85, 15), "end_pos": (100, 30), "full_name": "Inside Forward (Left)", "start_description": "Defends the flank.", "end_description": "Cuts aggressively inside into the penalty area to act as a striker."},
            "RW": {"start_pos": (85, 65), "end_pos": (100, 50), "full_name": "Inside Forward (Right)", "start_description": "Defends the flank.", "end_description": "Cuts aggressively inside into the penalty area to act as a striker."},
            "F9": {"start_pos": (100, 40), "end_pos": (70, 40), "full_name": "False 9", "start_description": "Starts as a traditional striker to pin the defense.", "end_description": "Drops deep into the midfield, creating a 4v3 numerical advantage."}
        }
    },

    # =========================================================================
    # JÜRGEN KLOPP (LIVERPOOL GEGENPRESSING)
    # =========================================================================
    "Klopp - 4-3-3 (Heavy Metal Pressing)": {
        "tactical_concept": "The iconic Gegenpressing. Out of possession, the front three compress the pitch inwards, forcing the opponent into central traps where midfielders squeeze high to trigger an immediate turnover.",
        "roles": {
            "GK": {"start_pos": (8, 40), "end_pos": (18, 40), "full_name": "Sweeper Keeper", "start_description": "Stays within the penalty area.", "end_description": "Pushes high outside the box to clear long balls behind the high line."},
            "LB": {"start_pos": (25, 15), "end_pos": (40, 12), "full_name": "Pressing Fullback", "start_description": "Maintains lateral structural coverage.", "end_description": "Squeezes high up the touchline to intercept clearance paths."},
            "LCB": {"start_pos": (22, 30), "end_pos": (35, 30), "full_name": "Covering Center-Back", "start_description": "Controls deep defensive line.", "end_description": "Pushes up to the halfway line to maintain a compact block."},
            "RCB": {"start_pos": (22, 50), "end_pos": (35, 50), "full_name": "Aggressive Center-Back", "start_description": "Controls deep defensive line.", "end_description": "Engages immediately with opposing strikers attempting to drop."},
            "RB": {"start_pos": (25, 65), "end_pos": (40, 68), "full_name": "Pressing Fullback", "start_description": "Maintains lateral structural coverage.", "end_description": "Squeezes high up the touchline to intercept clearance paths."},
            "LCM": {"start_pos": (48, 28), "end_pos": (62, 24), "full_name": "Shuttling Midfielder", "start_description": "Positions in a narrow mid-block.", "end_description": "Sprints horizontally to trap the opponent against the sideline."},
            "CDM": {"start_pos": (45, 40), "end_pos": (58, 40), "full_name": "The Anchor (Fabinho role)", "start_description": "Shields the central defensive channel.", "end_description": "Pushes up to win second balls and aerial duels from panicked clearances."},
            "RCM": {"start_pos": (48, 52), "end_pos": (62, 56), "full_name": "Engine Midfielder (Henderson role)", "start_description": "Positions in a narrow mid-block.", "end_description": "Covers the wide right space vacated by the advancing fullback."},
            "LW": {"start_pos": (72, 18), "end_pos": (76, 32), "full_name": "Inside Presser (Mané role)", "start_description": "Positions wide out of possession.", "end_description": "Presses the opposition center-back diagonally, cutting off the pass to the fullback."},
            "RW": {"start_pos": (72, 62), "end_pos": (76, 48), "full_name": "Inside Presser (Salah role)", "start_description": "Positions wide out of possession.", "end_description": "Presses the opposition center-back diagonally, cutting off the pass to the fullback."},
            "ST": {"start_pos": (78, 40), "end_pos": (72, 40), "full_name": "Press Trigger (Firmino role)", "start_description": "Leads the defensive line block.", "end_description": "Drops onto the opposition holding midfielder, cutting off the central exit."}
        }
    },
    "Klopp - 2-3-5 (Attacking Fullbacks Build-up)": {
        "tactical_concept": "In possession, both fullbacks (Trent and Robertson) push extremely high to become wingers. The central midfielders tuck inside, forming a 2-3-5 structure to overwhelm the opposition box.",
        "roles": {
            "GK": {"start_pos": (5, 40), "end_pos": (15, 40), "full_name": "Distributor Keeper", "start_description": "Remains on the goal-line.", "end_description": "Acts as an open option to switch play from deep."},
            "LB": {"start_pos": (25, 15), "end_pos": (85, 10), "full_name": "Winger Fullback (Robertson)", "start_description": "Positioned as a traditional left fullback.", "end_description": "Hugs the left touchline at the edge of the final third to cross."},
            "LCB": {"start_pos": (22, 30), "end_pos": (35, 28), "full_name": "Left Center-Back (Van Dijk)", "start_description": "Left central defender.", "end_description": "Stays deep, covering the entire left half of the pitch against counters."},
            "RCB": {"start_pos": (22, 50), "end_pos": (35, 52), "full_name": "Right Center-Back", "start_description": "Right central defender.", "end_description": "Stays deep, protecting the central zone."},
            "RB": {"start_pos": (25, 65), "end_pos": (68, 55), "full_name": "Inverted Playmaker Fullback (Trent)", "start_description": "Positioned as a traditional right fullback.", "end_description": "Inverts into the right half-space/midfield to dictate play with long balls."},
            "LCM": {"start_pos": (48, 28), "end_pos": (55, 25), "full_name": "Left Cover Midfielder", "start_description": "Left central midfielder.", "end_description": "Sits deep behind the left fullback to prevent counter attacks."},
            "CDM": {"start_pos": (45, 40), "end_pos": (52, 40), "full_name": "Holding Anchor", "start_description": "Defensive central midfielder.", "end_description": "Anchors the midfield line, staying behind the ball."},
            "RCM": {"start_pos": (48, 52), "end_pos": (76, 68), "full_name": "Half-Space Underlapper", "start_description": "Right central midfielder.", "end_description": "Runs into the wide right channel to combine with the winger."},
            "LW": {"start_pos": (72, 18), "end_pos": (90, 26), "full_name": "Inside Forward (Left)", "start_description": "Positioned on the left wing.", "end_description": "Enters the penalty box to attack the back post."},
            "RW": {"start_pos": (72, 62), "end_pos": (90, 80), "full_name": "Width-Holding Winger (Salah)", "start_description": "Positioned on the right wing.", "end_description": "Maintains wide right positioning to isolate defenders 1v1."},
            "ST": {"start_pos": (78, 40), "end_pos": (95, 45), "full_name": "Target Finisher", "start_description": "Central striker.", "end_description": "Pins central defenders inside the 6-yard box."}
        }
    },

    # =========================================================================
    # CARLO ANCELOTTI (REAL MADRID HYBRID HYBRID)
    # =========================================================================
    "Ancelotti - 4-4-2 (Asymmetric Defensive Block)": {
        "tactical_concept": "Ancelotti's trademark defensive adaptability. Out of possession, a nominal 4-3-1-2 / 4-3-3 transitions into a rigid 4-4-2 block, with the left central midfielder shifting wide to close the flank.",
        "roles": {
            "GK": {"start_pos": (5, 40), "end_pos": (8, 40), "full_name": "Traditional Keeper", "start_description": "Guards the net line.", "end_description": "Stays focused on shot-stopping positions."},
            "LB": {"start_pos": (22, 15), "end_pos": (24, 18), "full_name": "Defensive Fullback", "start_description": "Positioned in the wide left defensive slot.", "end_description": "Tucks inside slightly to secure a compact back-four chain."},
            "LCB": {"start_pos": (20, 32), "end_pos": (22, 32), "full_name": "Central Stopper", "start_description": "Maintains the left-center channel.", "end_description": "Maintains a strict low-block central position."},
            "RCB": {"start_pos": (20, 48), "end_pos": (22, 48), "full_name": "Central Cover", "start_description": "Maintains the right-center channel.", "end_description": "Maintains a strict low-block central position."},
            "RB": {"start_pos": (22, 65), "end_pos": (24, 62), "full_name": "Covering Fullback", "start_description": "Positioned in the wide right defensive slot.", "end_description": "Stays deep to monitor opposition winger movements."},
            "LM": {"start_pos": (45, 25), "end_pos": (42, 15), "full_name": "Asymmetric Left Midfielder (Bellingham)", "start_description": "Positioned as an advanced central midfielder.", "end_description": "Drops deep and shifts wide to create a flat 4-man midfield wall."},
            "LCM": {"start_pos": (42, 35), "end_pos": (42, 32), "full_name": "Defensive Pivot", "start_description": "Maintains left-midfield zone.", "end_description": "Holds a solid central double-pivot block."},
            "RCM": {"start_pos": (42, 50), "end_pos": (42, 48), "full_name": "Holding Midfielder (Valverde)", "start_description": "Maintains right-midfield zone.", "end_description": "Holds the right side of the central double-pivot block."},
            "RM": {"start_pos": (45, 60), "end_pos": (42, 65), "full_name": "Right Midfielder", "start_description": "Positioned as an advanced right midfielder.", "end_description": "Drops into the wide right midfield lane to secure the flank."},
            "LS": {"start_pos": (70, 30), "end_pos": (62, 33), "full_name": "Counter Target (Vinícius Jr)", "start_description": "Left forward.", "end_description": "Sits on the shoulder of the defender, ready to sprint."},
            "RS": {"start_pos": (70, 50), "end_pos": (60, 47), "full_name": "Pressing Forward (Rodrygo)", "start_description": "Right forward.", "end_description": "Harasses the ball-carrier while maintaining counter-attack readiness."}
        }
    },
    "Ancelotti - 3-2-5 (Kroos Deep Build-up Box)": {
        "tactical_concept": "The Salida Lavolpiana variation. A legendary central midfielder (Toni Kroos role) drops into the left-back channel, allowing the left fullback to fly forward, turning the build-up into a highly fluid 3-2-5.",
        "roles": {
            "GK": {"start_pos": (5, 40), "end_pos": (12, 40), "full_name": "Distribution Anchor", "start_description": "Traditional positioning.", "end_description": "Forms the base of the deep passing diamond."},
            "LB": {"start_pos": (22, 15), "end_pos": (82, 12), "full_name": "Wing-Back Attacker", "start_description": "Positioned deep on the left touchline.", "end_description": "Overlaps aggressively into the final third to act as a left winger."},
            "LCB": {"start_pos": (20, 32), "end_pos": (26, 36), "full_name": "Left Center-Back", "start_description": "Left-sided center defender.", "end_description": "Shifts to the absolute center of a temporary 3-man backline."},
            "RCB": {"start_pos": (20, 48), "end_pos": (26, 52), "full_name": "Right Center-Back", "start_description": "Right-sided center defender.", "end_description": "Becomes the right-sided center-back of the back three."},
            "RB": {"start_pos": (22, 65), "end_pos": (35, 68), "full_name": "Rest Defense Fullback", "start_description": "Positioned deep on the right touchline.", "end_description": "Tucks inside to become the right-sided wide center-back."},
            "LCM": {"start_pos": (42, 30), "end_pos": (22, 20), "full_name": "The Deep Quarterback (Kroos role)", "start_description": "Left central midfielder.", "end_description": "Drops completely between the LCB and the touchline to dictate play with zero pressure."},
            "RCM": {"start_pos": (42, 50), "end_pos": (52, 45), "full_name": "Midfield Pivot Anchor", "start_description": "Right central midfielder.", "end_description": "Forms a central midfield double-pivot with the attacking midfielder."},
            "AM": {"start_pos": (62, 40), "end_pos": (52, 32), "full_name": "Surging Midfielder (Bellingham)", "start_description": "Attacking midfielder behind the front line.", "end_description": "Drops back slightly to form the double-pivot link with the RCM."},
            "LW": {"start_pos": (78, 25), "end_pos": (92, 28), "full_name": "Inside Creator (Vinícius Jr)", "start_description": "Starts wide left.", "end_description": "Cuts inside into the left half-space to carry or shoot."},
            "RW": {"start_pos": (78, 60), "end_pos": (92, 68), "full_name": "Flank Infiltrator (Rodrygo)", "start_description": "Starts wide right.", "end_description": "Hugs the right touchline to provide total tactical width."},
            "ST": {"start_pos": (95, 40), "end_pos": (102, 40), "full_name": "Space Opener", "start_description": "Central striker.", "end_description": "Stays high inside the box to push back the center-backs."}
        }
    }
}