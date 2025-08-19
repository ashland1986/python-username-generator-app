import random
import tkinter as tk
from tkinter import messagebox
import pyperclip

# Lists for generating usernames
adjectives = ["Cool", "Swift", "Brave", "Wise", "Fierce", "Lucky", "Bold", "Shiny", "Epic", "Mystic"]
nouns = ["Wolf", "Star", "Hawk", "Fox", "River", "Cloud", "Tiger", "Eagle", "Moon", "Flame"]
numbers = list(range(10, 1000))

entry_username = None  # Global variable for the entry field

def generate_username():
    """Generate a random username by combining an adjective, noun, and number."""
    adjective = random.choice(adjectives)
    noun = random.choice(nouns)
    number = random.choice(numbers)
    username = f"{adjective}{noun}{number}"
    return username

def display_username():
    """Display a generated username in the entry field and handle errors."""
    try:
        username = generate_username()
        print(f"Generated Username: {username}")  # Debugging output
        print("Entry field before update:", entry_username)  # Debugging output
        entry_username.delete(0, tk.END)
        entry_username.insert(0, username)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate username: {str(e)}")

def copy_to_clipboard():
    """Copy the current username to the clipboard."""
    username = entry_username.get()
    if username:
        pyperclip.copy(username)
        messagebox.showinfo("Success", "Username copied to clipboard!", icon="info")
    else:
        messagebox.showwarning("Warning", "No username to copy!", icon="warning")

def create_gui():
    """Create a sleek, modern GUI for the username generator."""
    global entry_username
    # Initialize main window
    window = tk.Tk()
    window.title("Username Generator")
    window.geometry("400x300")
    window.resizable(False, False)
    window.configure(bg="#2b2d42")  # Dark theme background

    # Configure styles
    label_style = {"bg": "#2b2d42", "fg": "#edf2f4", "font": ("Helvetica", 16, "bold")}
    entry_style = {"bg": "#3d405b", "fg": "#edf2f4", "font": ("Helvetica", 14), "insertbackground": "#edf2f4", "bd": 2, "relief": "solid"}
    button_style = {
        "bg": "#ef233c",  # Red accent color
        "fg": "#edf2f4",
        "font": ("Helvetica", 12, "bold"),
        "activebackground": "#d90429",
        "relief": "flat",
        "cursor": "hand2"
    }
    instruction_style = {"bg": "#2b2d42", "fg": "#8d99ae", "font": ("Helvetica", 10)}

    # Main frame for better layout control
    frame = tk.Frame(window, bg="#2b2d42")
    frame.pack(expand=True)

    # Title label
    label = tk.Label(frame, text="Username Generator", **label_style)
    label.pack(pady=20)

    # Entry field for username with built-in border
    entry_username = tk.Entry(frame, width=25, justify="center", **entry_style)
    entry_username.pack(pady=10, ipady=5)

    # Generate button
    btn_generate = tk.Button(frame, text="Generate", command=display_username, **button_style)
    btn_generate.pack(pady=15, ipadx=20, ipady=5)

    # Copy to clipboard button
    btn_copy = tk.Button(frame, text="Copy to Clipboard", command=copy_to_clipboard, **button_style)
    btn_copy.pack(pady=10, ipadx=20, ipady=5)

    # Instructions label
    instructions = tk.Label(frame, text="Click 'Generate' to create a unique username!", **instruction_style)
    instructions.pack(pady=15)

    # Start the main loop
    window.mainloop()

def main():
    """Main function to run the username generator."""
    create_gui()

if __name__ == "__main__":
    main()