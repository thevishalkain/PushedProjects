# Import Tkinter to create the graphical UI.
import tkinter as tk

# Import random to generate random numbers for dice roll.
import random

# Create the main application window.
root = tk.Tk()

# Title to be displayed in window's title bar.
root.title("Python Dice Roller")

# Set the dimensions.
root.geometry("450x550")

# Disabling window resizing to maintain the intended layout.
root.resizable(False, False)

# Setting colors for the application.
BG_COLOR = "#1e1e2e"
BUTTON_COLOR = "#28a745"
TEXT_COLOR = "#ffffff"
DICE_COLOR = "#ffffff"
DOT_COLOR = "#222222"

# Apply the BG color to the main window.
root.configure(bg=BG_COLOR)

# Total dice rolls.
roll_count = 0

# Initially, the dice displays the number 1.
current_value = 1

# Track whether the dice is currently rolling.
is_rolling = False

# Dictionary containing dot positions for each dice face.
dice_positions = {
    1: [(2,2)],
    2: [(1,1), (3,3)],
    3: [(1,1), (2,2), (3,3)],
    4: [(1,1), (3,1), (1,3), (3,3)],
    5: [(1,1), (3,1), (2,2), (1,3), (3,3)],
    6: [(1,1), (1,2) ,(1,3) ,(3,1) ,(3,2) ,(3,3)]
}

# Create the dice canvas.
canvas = tk.Canvas(
    root,
    width=200,
    height=200,
    bg=BG_COLOR,
    highlightthickness=0
)

# Pady adds vertical spacing around the canvas.
canvas.pack(pady=25)

# Function to draw a dice face.
def draw_dice(number):

    # This prevents old dice graphics from overlapping.
    canvas.delete("all")

    # Draw the square representing the dice face.
    canvas.create_rectangle(
        20, 20,            # Top-left corner coordinates
        180, 180,          # Bottom-right corner coordinates
        fill=DICE_COLOR,   # Fill the square with white.
        outline=""         # Remove the square's outline.
    )

    # Retrieve the dot positions for the specified number.
    for x, y in dice_positions[number]:

        # Converting the logical dot positions into canvas pixels.
        center_x = 20 + x * 40
        center_y = 20 + y * 40

        # Draw a circular dot at the calculated position.
        canvas.create_oval(
            center_x - 10,    # Left boundary.
            center_y - 10,    # Top boundary.
            center_x + 10,    # Right boundary.
            center_y + 10,    # Bottom boundary.
            fill=DOT_COLOR,   # Dot color.
            outline = ""      # Remove the dot outline.
        ) 

# Function to animate the dice.
def animate_dice(steps=10):
    global current_value
    global roll_count
    global is_rolling

    # Continue the animation while steps remain.
    if steps > 0:
        current_value = random.randint(1, 6)

        # Update the dice face displayed on the canvas.
        draw_dice(current_value)

        # Executes the specified callback after a delay measured in milliseconds.
        root.after(
        80,

        # Lambda creates function that calls animate_dice() with one fewer step.
        # This creates the appearance of a rolling dice.
        lambda: animate_dice(steps - 1)
        )

    else:

        # Animation has finished
        roll_count += 1
        # Increase the completed roll counter by 1.
        is_rolling = False
        # Updates the result label with the final dice value.
        result_label.config(
            text=f"You rolled a {current_value}!"
        )
        # Updates the label displaying total completed rolls.
        counter_label.config(
            text=f"Total Rolls: {roll_count}"
        )
        
        # Enables the roll button for another roll.
        roll_button.config(
            state=tk.NORMAL,
            text="ROLL AGAIN"
        )

# Function to start a dice roll.
def roll_dice(event=None):

    global is_rolling

    # Prevent rolling during animation.
    if is_rolling:
        return

    is_rolling = True

    # Disable button while rolling.
    roll_button.config(
        state=tk.DISABLED,
        text="Rolling..."
    )

    # Updates the result message while the dice is rolling.
    result_label.config(
        text="Rolling the dice..."
    )
    # Call the animation function.
    animate_dice()

# Create the main heading label.
title_label = tk.Label(
    root,                           # Parent window.
    text="DICE ROLLER",             # Text displayed.
    font=("Arial", 26, "bold"),     # Font family, size, style. 
    fg=TEXT_COLOR,                  # Test color.
    bg=BG_COLOR                     # BG color.
)

# Display the title with vertical spacing.
title_label.pack(pady=25)

# Create a subtitle displayed below the main heading.
subtitle_label = tk.Label(
    root,
    text="Test your luck!",
    font=("Arial", 13),
    fg="#aaaaaa",
    bg=BG_COLOR
)

# Display the subtitle.
subtitle_label.pack()

# Display the initial dice face.
draw_dice(current_value)


# Create result label to display instructions and dice results.
result_label = tk.Label(
    root,
    text="Click the button to roll!",
    font=("Arial", 16, "bold"),
    fg=TEXT_COLOR,
    bg=BG_COLOR
)

# Display the result label.
result_label.pack(pady=10)

# Create an interactive button to start the dice roll.
roll_button = tk.Button(
    root,
    text="🎲 ROLL DICE",
    font=("Arial", 15, "bold"),
    bg=BUTTON_COLOR,
    fg="white",
    activebackground="#218838",
    activeforeground="white",
    width=18,
    height=2,
    relief=tk.FLAT,
    cursor="hand2",
    command=roll_dice
)

# Display the roll button.
roll_button.pack(pady=15)

# Create a label showing the number of completed rolls.
counter_label = tk.Label(
    root,
    text="Total Rolls: 0",
    font=("Arial", 12),
    fg="#bbbbbb",
    bg=BG_COLOR
)

# Display the roll counter.
counter_label.pack(pady=5)

# Bind the keyboard spacebar to the roll dice() function.
root.bind("<space>", roll_dice)

# Start the Tkinter event loop.
root.mainloop()



