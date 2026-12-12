Author: [Samantha Walker]
Course: IT 140 - Introduction to Scripting
Project Two: Haunted Castle Text-Based Adventure Game

def show_instructions():
"""Print the game title, objective, and valid player commands."""
print("============================================================")
print("Haunted Castle: Rise of the Ghost King")
print("Collect all 6 mystical items to banish the Ghost King,")
print("or be trapped in the castle forever!")
print("Move commands: go north, go south, go east, go west")
print("Add to Inventory: get 'item name'")
print("============================================================")

def show_status(current_room, inventory, rooms):
"""Display the player's current room, inventory, and any visible item."""
print(f"
You are in the {current_room}")
print(f"Inventory: {inventory}")
if "item" in rooms[current_room]:
print(f"You see a {rooms[current_room]['item']}")
print("----------------------")

def main():
"""Run the main gameplay loop."""
# Dictionary linking all rooms, valid directions, items, and the villain
rooms = {
"Entrance Hall": {
"north": "Library",
"south": "Garden",
"east": "Dining Room",
"west": "Ballroom",
},
"Library": {
"south": "Entrance Hall",
"west": "Study",
"item": "Ancient Key",
},
"Study": {
"east": "Library",
"item": "Ghost Trap",
},
"Ballroom": {
"east": "Entrance Hall",
"item": "Spell Book",
},
"Garden": {
"north": "Entrance Hall",
"item": "Crystal Orb",
},
"Dining Room": {
"west": "Entrance Hall",
"south": "Kitchen",
"item": "Magic Candle",
},
"Kitchen": {
"north": "Dining Room",
"south": "Throne Room",
"item": "Silver Shield",
},
"Throne Room": {
"north": "Kitchen",
"item": "Ghost King", # Villain
},
}
villain_room = "Throne Room"
total_items = 6
current_room = "Entrance Hall"
inventory = []
show_instructions()
# Main gameplay loop
while True:
show_status(current_room, inventory, rooms)
# Prompt player for command and clean up extra spaces
command = input("Enter your move: ").strip()
command_parts = command.split(maxsplit=1)
# Validate that both an action and target were entered
if len(command_parts) < 2:
print("Invalid command! Please enter 'go <direction>' or 'get <item name>'.")
continue
action = command_parts[0].lower()
target = command_parts[1]
# Handle movement commands
if action == "go":
direction = target.lower()
if direction in rooms[current_room]:
current_room = rooms[current_room][direction]
# Check win/loss condition if the player enters the villain's room
if current_room == villain_room:
if len(inventory) == total_items:
print("
Congratulations! You collected all 6 items and banished the Ghost King!")
else:
print("
BOO! The Ghost King captured your soul before you found all the items... GAME OVER!")
print("Thanks for playing the game. Hope you enjoyed it.")
break
else:
print("You can't go that way! There is a solid stone wall blocking your path.")
# Handle item collection commands
elif action == "get":
room_item = rooms[current_room].get("item")
if room_item and target.lower() == room_item.lower():
inventory.append(room_item)
del rooms[current_room]["item"]
print(f"{room_item} added to your inventory!")
else:
print(f"Can't get {target}!")
# Handle any other unrecognized command
else:
print("Invalid command! Please enter 'go <direction>' or 'get <item name>'.")

if __name__ == "__main__":
main()
