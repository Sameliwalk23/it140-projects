Author: [Samantha Walker]
Course: IT-140
Assignment: 6-4 Milestone: Moving Between Rooms
A dictionary for the simplified dragon text game.
The dictionary links a room to other rooms.
rooms = {
'Great Hall': {'south': 'Bedroom'},
'Bedroom': {'north': 'Great Hall', 'east': 'Cellar'},
'Cellar': {'west': 'Bedroom'}
}
Set the player's starting room
current_room = 'Great Hall'
Define valid movement directions
valid_directions = ['north', 'south', 'east', 'west']
Display welcome message and basic instructions
print("Welcome to the Dragon Text Game (Movement Prototype)!")
print("Commands: go North, go South, go East, go West, or exit
")
Main gameplay loop
while True:
# Display the player's current location
print(f"You are currently in the {current_room}.")
print("-" * 40)
# Prompt the player for their next move and standardize formatting
user_input = input("Enter your move: ").strip().lower()
# Check if the player wants to quit the game
if user_input == 'exit':
print("Thanks for playing! Exiting the game...")
break
# Split the input into words to check for 'go [direction]' format
command_parts = user_input.split()
# Validate that the player typed 'go' followed by a valid cardinal direction
if len(command_parts) == 2 and command_parts[0] == 'go' and command_parts[1] in valid_directions:
direction = command_parts[1]
# Check if the chosen direction is an available exit from the current room
if direction in rooms[current_room]:
current_room = rooms[current_room][direction]
print(f"
You moved {direction} into the {current_room}.
")
else:
print("
You can't go that way! There is a wall or blocked path.
")
# Handle invalid commands (typos, single words other than 'exit', etc.)
else:
print("
Invalid command! Please enter 'go [direction]' (e.g., 'go south') or 'exit'.
")
