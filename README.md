# Professional PyQt5 Calculator

A modern, feature-rich desktop calculator application built with PyQt5, featuring a sleek dark theme, calculation history, memory functions, and full keyboard support.

![Calculator Screenshot](screenshot.png)

## Features

### Core Functionality
- ✅ **Basic Arithmetic Operations**: Addition (+), Subtraction (-), Multiplication (×), Division (÷)
- ✅ **Decimal Support**: Perform calculations with decimal numbers
- ✅ **Negative Numbers**: Toggle positive/negative with the ± button
- ✅ **Order of Operations**: Follows standard mathematical precedence

### Advanced Features
- 📝 **Calculation History**: View all your previous calculations in a scrollable panel
- 💾 **Memory Functions**: Store and recall values with MC, MR, M+, M- buttons
- ⌨️ **Keyboard Support**: Full keyboard input for faster calculations
- 🎨 **Modern UI**: Professional dark theme with color-coded buttons
- 🖱️ **Interactive History**: Click on any history item to reuse the result

### User Interface
- **Display**: Large, easy-to-read display showing current input and results
- **Memory Indicator**: Shows current value stored in memory
- **Button Grid**: Organized layout similar to standard calculators
- **History Panel**: Resizable panel showing calculation history
- **Color-Coded Buttons**:
  - Gray: Numbers and decimal point
  - Orange: Operators (+, -, ×, ÷)
  - Green: Equals button
  - Red: Clear functions (C, CE, Backspace)
  - Blue: Memory functions (MC, MR, M+, M-)

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone or Download
Download the calculator files to your computer or clone the repository.

### Step 2: Install Dependencies
Open a terminal/command prompt in the calculator directory and run:

```bash
pip install -r requirements.txt
```

This will install PyQt5, the only required dependency.

### Step 3: Run the Calculator
```bash
python calculator.py
```

## Usage Guide

### Basic Operations

1. **Simple Calculation**:
   - Click number buttons to enter values
   - Click an operator (+, -, ×, ÷)
   - Enter the second number
   - Press = or Enter to see the result

2. **Example**: To calculate 25 + 17:
   - Click: 2 → 5 → + → 1 → 7 → =
   - Result: 42

### Button Functions

| Button | Function |
|--------|----------|
| 0-9 | Number input |
| . | Decimal point |
| ± | Toggle positive/negative |
| + - × ÷ | Arithmetic operators |
| = | Calculate result |
| C | Clear all (reset calculator) |
| CE | Clear entry (clear current input) |
| ⌫ | Backspace (delete last character) |
| MC | Memory Clear (set memory to 0) |
| MR | Memory Recall (retrieve stored value) |
| M+ | Memory Add (add current value to memory) |
| M- | Memory Subtract (subtract current value from memory) |

### Memory Functions

1. **Store a Value**:
   - Enter a number (e.g., 100)
   - Click M+ to add it to memory
   - The memory indicator will show "Memory: 100"

2. **Recall a Value**:
   - Click MR to insert the memory value into the display

3. **Clear Memory**:
   - Click MC to reset memory to 0

4. **Memory Arithmetic**:
   - M+ adds the current display value to memory
   - M- subtracts the current display value from memory

### Calculation History

- **View History**: All calculations appear in the right panel
- **Reuse Results**: Click any history item to use its result in a new calculation
- **Clear History**: Click "Clear History" button to remove all entries

### Keyboard Shortcuts

| Key | Function |
|-----|----------|
| 0-9 | Number input |
| + | Addition |
| - | Subtraction |
| * | Multiplication |
| / | Division |
| . or , | Decimal point |
| Enter | Calculate (=) |
| Backspace | Delete last character |
| Delete | Clear entry (CE) |
| Escape | Clear all (C) |

## Examples

### Example 1: Basic Calculation
```
Input: 15 + 27
Output: 42
History: "15 + 27 = 42"
```

### Example 2: Complex Expression
```
Input: 100 - 25 × 2
Output: 50
History: "100 - 25 × 2 = 50"
```

### Example 3: Using Memory
```
1. Enter 50, click M+ (Memory: 50)
2. Enter 30, click M+ (Memory: 80)
3. Click MR to recall 80
4. Calculate 80 ÷ 4 = 20
```

### Example 4: Using History
```
1. Calculate: 25 × 4 = 100
2. Calculate: 50 + 30 = 80
3. Click on "25 × 4 = 100" in history
4. Display shows: 100
5. Continue with: 100 - 20 = 80
```

## Error Handling

The calculator handles common errors gracefully:

- **Division by Zero**: Displays "Error: Division by zero"
- **Invalid Expression**: Displays "Error: Invalid expression"
- **Malformed Input**: Prevents invalid operations

## Troubleshooting

### PyQt5 Installation Issues

**Windows**:
```bash
pip install PyQt5
```

**macOS**:
```bash
pip3 install PyQt5
```

**Linux**:
```bash
sudo apt-get install python3-pyqt5
# or
pip install PyQt5
```

### Application Won't Start

1. Verify Python version:
   ```bash
   python --version
   ```
   Should be 3.7 or higher

2. Verify PyQt5 installation:
   ```bash
   python -c "import PyQt5; print(PyQt5.__version__)"
   ```

3. Check for error messages in the terminal

### Display Issues

- If buttons appear too small/large, the application will scale based on your system DPI settings
- Try adjusting your system display scaling if needed

## Technical Details

### Architecture
- **Framework**: PyQt5
- **Language**: Python 3.7+
- **UI Components**: QMainWindow, QGridLayout, QSplitter, QListWidget
- **Styling**: Qt StyleSheets (CSS-like)

### File Structure
```
Calculator_Bob_builder/
├── calculator.py       # Main application file
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

### Code Organization
- `Calculator` class: Main application window
- `init_ui()`: UI setup and styling
- `button_clicked()`: Button event handler
- `calculate()`: Expression evaluation
- `keyPressEvent()`: Keyboard input handler
- History management methods
- Memory function handlers

## Customization

### Changing Colors

Edit the `setStyleSheet()` calls in `calculator.py` to customize colors:

```python
# Example: Change operator button color
button.setStyleSheet("""
    QPushButton {
        background-color: #your-color-here;
        ...
    }
""")
```

### Adding New Functions

To add new calculator functions:

1. Add a button in the `buttons` list in `init_ui()`
2. Handle the button click in `button_clicked()`
3. Implement the function logic

## Contributing

Feel free to fork this project and submit pull requests for:
- Bug fixes
- New features
- UI improvements
- Documentation updates

## License

This project is open source and available for personal and educational use.

## Support

For issues, questions, or suggestions:
1. Check the Troubleshooting section
2. Review the examples
3. Ensure all dependencies are installed correctly

## Version History

- **v1.0.0** (2026-06-08)
  - Initial release
  - Basic arithmetic operations
  - Memory functions
  - Calculation history
  - Keyboard support
  - Modern dark theme UI

---

**Enjoy calculating!** 🧮