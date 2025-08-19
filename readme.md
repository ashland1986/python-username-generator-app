# Username Generator

A sleek, modern desktop application for generating unique usernames with a beautiful dark-themed GUI built using Python and Tkinter.

## Features

- **Random Username Generation**: Creates unique usernames by combining adjectives, nouns, and numbers
- **Modern Dark Theme**: Clean, professional interface with a dark color scheme
- **One-Click Copy**: Copy generated usernames directly to your clipboard
- **User-Friendly**: Simple, intuitive interface suitable for all users
- **Error Handling**: Robust error handling with informative messages

## Screenshots

The application features a modern dark theme with:
![alt text](image.png)
- Clean typography using Helvetica fonts
- Dark background (#2b2d42) with light text
- Red accent buttons for actions
- Centered layout with proper spacing

## Requirements

- Python 3.6 or higher
- Required Python packages:
  - `tkinter` (usually included with Python)
  - `pyperclip`
  - `random` (built-in)

## Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd username-generator
   ```

2. **Install required dependencies**
   ```bash
   pip install pyperclip
   ```
   
   Note: `tkinter` comes pre-installed with most Python distributions. If you encounter issues, install it using:
   - **Ubuntu/Debian**: `sudo apt-get install python3-tk`
   - **macOS**: Usually included with Python
   - **Windows**: Usually included with Python

## Usage

1. **Run the application**
   ```bash
   python username_generator.py
   ```

2. **Generate usernames**
   - Click the "Generate" button to create a new random username
   - The username will appear in the text field
   - Click "Copy to Clipboard" to copy the username for use elsewhere

3. **Username format**
   - Generated usernames follow the pattern: `[Adjective][Noun][Number]`
   - Example: `BraveWolf247`, `EpicStar892`, `SwiftHawk156`

## Customization

You can easily customize the username generation by modifying the lists in the code:

```python
# Add your own adjectives
adjectives = ["Cool", "Swift", "Brave", "Wise", "Fierce", "Lucky", "Bold", "Shiny", "Epic", "Mystic"]

# Add your own nouns
nouns = ["Wolf", "Star", "Hawk", "Fox", "River", "Cloud", "Tiger", "Eagle", "Moon", "Flame"]

# Modify the number range
numbers = list(range(10, 1000))  # Numbers from 10 to 999
```

## Code Structure

```
username_generator.py
├── generate_username()     # Core username generation logic
├── display_username()      # Updates GUI with new username
├── copy_to_clipboard()     # Handles clipboard operations
├── create_gui()           # Creates and configures the GUI
└── main()                 # Entry point of the application
```

## Color Scheme

The application uses a carefully selected dark theme:

- **Background**: #2b2d42 (Dark blue-gray)
- **Text**: #edf2f4 (Light gray)
- **Entry Field**: #3d405b (Medium blue-gray)
- **Buttons**: #ef233c (Red accent)
- **Button Hover**: #d90429 (Darker red)
- **Instructions**: #8d99ae (Muted gray)

## Features in Detail

### Username Generation
- Combines random elements from three categories
- Ensures uniqueness through large combination possibilities
- Over 1 million possible combinations with default word lists

### Clipboard Integration
- Uses `pyperclip` for cross-platform clipboard support
- Provides user feedback when copy operation succeeds
- Handles edge cases when no username is generated

### Error Handling
- Try-catch blocks prevent application crashes
- User-friendly error messages via message boxes
- Debugging output for development purposes

## Contributing

Feel free to contribute to this project by:

1. Adding more adjectives and nouns to the word lists
2. Improving the GUI design
3. Adding new features like username validation
4. Implementing different username formats
5. Adding themes or customization options

## License

This project is open source and available under the [MIT License](LICENSE).

## Troubleshooting

### Common Issues

**"ModuleNotFoundError: No module named 'pyperclip'"**
- Solution: Install pyperclip using `pip install pyperclip`

**"ModuleNotFoundError: No module named 'tkinter'"**
- Solution: Install tkinter for your operating system (see Installation section)

**Application window appears blank**
- Solution: Ensure you're running Python 3.6 or higher
- Check that all dependencies are properly installed

**Copy to clipboard not working**
- Solution: Ensure pyperclip is installed and you have proper system permissions

## Future Enhancements

Potential features for future versions:
- Username strength/availability checking
- Multiple username format options
- Save favorite usernames
- Import/export custom word lists
- Light/dark theme toggle
- Username history
- Batch username generation

## Contact

For questions, suggestions, or bug reports, please open an issue in the repository.

---

**Enjoy generating awesome usernames! 🚀**