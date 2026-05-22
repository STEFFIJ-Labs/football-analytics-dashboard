FORMATIONS = {
    "4-4-2": {
        "GK":  [(10, 40)],
        "RB":  [(30, 70)],
        "RCB": [(30, 50)],
        "LCB": [(30, 30)],
        "LB":  [(30, 10)],
        "RM":  [(60, 70)],
        "RCM": [(60, 50)],
        "LCM": [(60, 30)],
        "LM":  [(60, 10)],
        "ST1": [(90, 45)],
        "ST2": [(90, 35)],
    },
    "4-3-3": {
        "GK":  [(10, 40)],
        "RB":  [(30, 70)],
        "RCB": [(30, 50)],
        "LCB": [(30, 30)],
        "LB":  [(30, 10)],
        "RCM": [(65, 55)],
        "CDM": [(50, 40)],
        "LCM": [(65, 25)],
        "RW":  [(95, 70)],
        "ST":  [(95, 40)],
        "LW":  [(95, 10)],
    },
    "4-2-3-1": {
        "GK":  [(10, 40)],
        "RB":  [(30, 70)],
        "RCB": [(30, 50)],
        "LCB": [(30, 30)],
        "LB":  [(30, 10)],
        "RDM": [(50, 50)],
        "LDM": [(50, 30)],
        "RAM": [(75, 65)],
        "CAM": [(75, 40)],
        "LAM": [(75, 15)],
        "ST":  [(95, 40)],
    },
    "3-5-2": {
        "GK":  [(10, 40)],
        "RCB": [(30, 60)],
        "CB":  [(30, 40)],
        "LCB": [(30, 20)],
        "RWB": [(55, 75)],
        "RCM": [(65, 55)],
        "CDM": [(50, 40)],
        "LCM": [(65, 25)],
        "LWB": [(55, 5)],
        "ST1": [(95, 45)],
        "ST2": [(95, 35)],
    },
}

ROLE_COLORS = {
    "GK":  "#f5a623",
    "RB":  "#4a90d9",  "LB":  "#4a90d9",
    "RCB": "#4a90d9",  "LCB": "#4a90d9",  "CB": "#4a90d9",
    "RWB": "#4a90d9",  "LWB": "#4a90d9",
    "CDM": "#7ed321",  "RDM": "#7ed321",  "LDM": "#7ed321",
    "CM":  "#7ed321",  "RCM": "#7ed321",  "LCM": "#7ed321",
    "CAM": "#b8e986",  "RAM": "#b8e986",  "LAM": "#b8e986",
    "RW":  "#e74c3c",  "LW":  "#e74c3c",
    "ST":  "#e74c3c",  "ST1": "#e74c3c",  "ST2": "#e74c3c",
    "RM":  "#7ed321",  "LM":  "#7ed321",
}

ROLE_DESCRIPTIONS = {
    "GK": {
        "full_name": "Goalkeeper",
        "description": "Last line of defense. Covers the entire goal area, commands the penalty box, organizes the defensive line, and starts build-up play with short or long distribution."
    },
    "RB": {
        "full_name": "Right Back",
        "description": "Defends the right flank against opposing wingers. Overlaps forward to support attacks, delivers crosses, and tracks back quickly to maintain defensive shape."
    },
    "LB": {
        "full_name": "Left Back",
        "description": "Defends the left flank against opposing wingers. Overlaps forward to support attacks, delivers crosses, and tracks back quickly to maintain defensive shape."
    },
    "RCB": {
        "full_name": "Right Center Back",
        "description": "Positioned right of center in a back four. Marks opposing forwards, wins aerial duels, blocks shots, and launches attacks with progressive passes or long balls."
    },
    "LCB": {
        "full_name": "Left Center Back",
        "description": "Positioned left of center in a back four. Marks opposing forwards, provides defensive cover, and initiates build-up play from deep."
    },
    "CB": {
        "full_name": "Center Back",
        "description": "Central pillar of the defense. Covers the central zone directly in front of goal, reads the game to intercept danger, and acts as the anchor of the defensive structure."
    },
    "RWB": {
        "full_name": "Right Wing Back",
        "description": "In a 3-5-2, covers the entire right flank alone — defending wide against wingers and sprinting forward to cross. Records the highest distance covered of any outfield player."
    },
    "LWB": {
        "full_name": "Left Wing Back",
        "description": "In a 3-5-2, covers the entire left flank alone — defending wide against wingers and driving forward to deliver crosses. Combines the duties of a full-back and a winger."
    },
    "CDM": {
        "full_name": "Central Defensive Midfielder",
        "description": "Sits in front of the back line as a defensive shield. Intercepts passes, breaks up attacks, and recycles possession simply. Acts as a positional anchor between defense and midfield."
    },
    "RDM": {
        "full_name": "Right Defensive Midfielder",
        "description": "Right side of a double pivot. Provides defensive cover on the right half-space, presses opposing midfielders, and supports both the right back and the central midfielders."
    },
    "LDM": {
        "full_name": "Left Defensive Midfielder",
        "description": "Left side of a double pivot. Screens the left channel, pressures opponents in midfield, and connects defense to attack by circulating the ball to teammates."
    },
    "RCM": {
        "full_name": "Right Central Midfielder",
        "description": "Right mezzala in a midfield three. Attacks the right half-space to create overloads, links with the right back and winger, and contributes both defensively and offensively."
    },
    "LCM": {
        "full_name": "Left Central Midfielder",
        "description": "Left mezzala in a midfield three. Exploits the left half-space to create chances, combines with the left back and winger, and covers defensive duties when out of possession."
    },
    "CM": {
        "full_name": "Central Midfielder",
        "description": "Engine of the team. Covers ground from box to box, supports both defense and attack, distributes the ball efficiently, and controls the tempo of play in the central zone."
    },
    "RM": {
        "full_name": "Right Midfielder",
        "description": "Covers the right side of a flat midfield four. Tracks back to defend the right flank, then pushes forward to support attacks — more industrious and deeper than a traditional right winger."
    },
    "LM": {
        "full_name": "Left Midfielder",
        "description": "Covers the left side of a flat midfield four. Combines defensive tracking duties on the left flank with attacking support, linking midfield and attack along the left channel."
    },
    "CAM": {
        "full_name": "Central Attacking Midfielder",
        "description": "The classic number 10. Operates in the space between midfield and attack, creates goal-scoring opportunities with key passes and dribbles, and is the primary creative force of the team."
    },
    "RAM": {
        "full_name": "Right Attacking Midfielder",
        "description": "Attacks from the right of a three-man attacking midfield. Exploits the right half-space between the winger and the striker, delivering through balls and arriving late into the box."
    },
    "LAM": {
        "full_name": "Left Attacking Midfielder",
        "description": "Attacks from the left of a three-man attacking midfield. Creates from the left half-space, combines with the left winger, and makes forward runs to support the lone striker."
    },
    "RW": {
        "full_name": "Right Winger",
        "description": "Wide attacking threat on the right flank. Beats defenders with pace and dribbling, delivers crosses into the box, or cuts inside to shoot. Stretches the opposition's defensive shape."
    },
    "LW": {
        "full_name": "Left Winger",
        "description": "Wide attacking threat on the left flank. Uses speed and skill to take on full-backs, creates chances with crosses or diagonal runs, and pins back the opposition's defensive line."
    },
    "ST": {
        "full_name": "Striker",
        "description": "Primary goal-scorer. Leads the attacking line, makes runs in behind the defense, holds up play to bring teammates into the game, and is the focal point of all attacking moves."
    },
    "ST1": {
        "full_name": "Striker 1 (Target / Advanced)",
        "description": "In a two-striker system, the more advanced or physical striker. Holds up the ball under pressure, wins aerial duels, and creates space for the second striker with intelligent movement."
    },
    "ST2": {
        "full_name": "Striker 2 (Shadow / Support)",
        "description": "In a two-striker system, the more mobile or technical striker. Makes runs into channels, arrives late into the box, and exploits the spaces opened by the first striker's movement."
    },
}