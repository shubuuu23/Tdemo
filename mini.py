import tkinter as tk
from tkinter import messagebox

# Initial vote counts
votes = {
    "JDS": 0,
    "CONGRESS": 0,
    "BJP": 0
}
# Function to handle voting
def vote(candidate):
    # Increment the vote count for the chosen candidate
    if candidate in votes:
        votes[candidate] += 1
        update_results()

# Function to update the displayed vote counts
def update_results():
    alice_votes_label.config(text=f"JDS: {votes['JDS']} votes")
    bob_votes_label.config(text=f"CONGRESS: {votes['CONGRESS']} votes")
    charlie_votes_label.config(text=f"BJP: {votes['BJP']} votes")
    winner_label.config(text=f"Winner: {get_winner()}")

# Function to get the current winner
def get_winner():
    # Get the candidate with the most votes
    winner = max(votes, key=votes.get)
    return winner

# Function to show the final results in a popup
def show_results():
    winner = get_winner()
    messagebox.showinfo("Voting Results", f"The winner is {winner} with {votes[winner]} votes.")

# Set up the main window
root = tk.Tk()
root.title("Voting System")
root.geometry("400x400")

# Create and place UI elements
header_label = tk.Label(root, text="Vote for Your Favorite Candidate", font=("Arial", 16))
header_label.pack(pady=20)

# Create vote buttons
vote_button_alice = tk.Button(root, text="Vote for JDS", width=20, command=lambda: vote("JDS"))
vote_button_alice.pack(pady=5)

vote_button_bob = tk.Button(root, text="Vote for CONGRESS", width=20, command=lambda: vote("CONGRESS"))
vote_button_bob.pack(pady=5)

vote_button_charlie = tk.Button(root, text="Vote for BJP", width=20, command=lambda: vote("BJP"))
vote_button_charlie.pack(pady=5)

# Display vote counts
alice_votes_label = tk.Label(root, text=f"JDS: {votes['JDS']} votes", font=("Arial", 12))
alice_votes_label.pack(pady=5)

bob_votes_label = tk.Label(root, text=f"CONGRESS: {votes['CONGRESS']} votes", font=("Arial", 12))
bob_votes_label.pack(pady=5)

charlie_votes_label = tk.Label(root, text=f"BJP: {votes['BJP']} votes", font=("Arial", 12))
charlie_votes_label.pack(pady=5)

# Display the winner label
winner_label = tk.Label(root, text="Winner: ", font=("Arial", 12))
winner_label.pack(pady=20)

# Results button
show_results_button = tk.Button(root, text="Show Results", width=20, command=show_results)
show_results_button.pack(pady=10)

# Run the main event loop
root.mainloop()
