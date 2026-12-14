# Demonstrat the KBC logic for count number of polls according to the option. among the total number of audience. display number of polls and total for every option.
import random

# 1. Define total audience size
total_audience = 100

# 2. Generate random splits that sum up to the total audience
# We pick 3 random split points between 0 and 100, sort them, and find the gaps
split_points = sorted([random.randint(0, total_audience) for _ in range(3)])

# 3. Calculate the vote count for each option based on the splits
votes_A = split_points[0]
votes_B = split_points[1] - split_points[0]
votes_C = split_points[2] - split_points[1]
votes_D = total_audience - split_points[2]

# 4. Display the results for every option
print("--- KBC AUDIENCE POLL RESULTS ---")
print(f"Option A: {votes_A} votes ({votes_A}%)")
print(f"Option B: {votes_B} votes ({votes_B}%)")
print(f"Option C: {votes_C} votes ({votes_C}%)")
print(f"Option D: {votes_D} votes ({votes_D}%)")
print("---------------------------------")
print(f"Total Audience Polls: {votes_A + votes_B + votes_C + votes_D}")


# suppose a programmer is writing a program that reads in a game ID and player count & print whether the user has the right number of player for game.

# 1. Define a dictionary mapping Game IDs to their exact required player counts
# format: "GAME_ID": required_players
game_database = {
    "G101": 4,  # e.g., Ludo / Square board games
    "G102": 2,  # e.g., Chess / Checkers
    "G103": 5,  # e.g., Certain team esports or board games
    "G104": 1   # e.g., Solitaire / Single player arcade
}

# 2. Read the Game ID and player count from the user
user_game_id = input("Enter Game ID (e.g., G101): ").strip().upper()

# 3. Check if the Game ID exists in our database
if user_game_id in game_database:
    # Read the player count as an integer
    user_player_count = int(input("Enter your current player count: "))
    required_players = game_database[user_game_id]

    # 4. Compare the player counts
    if user_player_count == required_players:
        print(f"Success! You have the right number of players for {user_game_id} ({required_players} players).")
    else:
        print(f"Error: {user_game_id} requires exactly {required_players} players, but you have {user_player_count}.")
else:
    print("Error: Game ID not found in the system.")


# write a program that read in an integer representing a visible light wave light in nanometers print the corresponding color using the following inclusive range.
# it start with 380 end 750
# Violet - 382 - 449
# Blue - 452 - 484
# cyon - 485 - 499
# green - 500 - 564
# yellow - 565 - 589
# orange - 592 - 624
# red - 625 - 750
# assume the input is within the light spectrom
# 1. Read the wavelength integer from the user
wavelength = int(input("Enter a wavelength in nanometers (380-750): "))

# 2. Determine the color based on the inclusive ranges
if 380 <= wavelength <= 449:
    color = "Violet / Near-Ultraviolet"
elif 450 <= wavelength <= 484:
    color = "Blue"
elif 485 <= wavelength <= 499:
    color = "Cyan"
elif 500 <= wavelength <= 564:
    color = "Green"
elif 565 <= wavelength <= 589:
    color = "Yellow"
elif 590 <= wavelength <= 624:
    color = "Orange"
elif 625 <= wavelength <= 750:
    color = "Red"
else:
    color = "Invalid input (outside the specified visible spectrum)"

# 3. Print the corresponding color
print(f"The color for {wavelength} nm is: {color}")