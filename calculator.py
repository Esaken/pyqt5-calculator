"""
Professional PyQt5 Calculator with History
A modern desktop calculator application featuring:
- Basic arithmetic operations
- Memory functions
- Calculation history
- Keyboard support
"""

import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QGridLayout, QPushButton, QLineEdit, 
                             QListWidget, QLabel, QSplitter)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class Calculator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Professional Calculator")
        self.setGeometry(100, 100, 600, 500)
        
        # Calculator state
        self.current_input = ""
        self.result = 0
        self.memory = 0
        self.history = []
        
        # Setup UI
        self.init_ui()
        
    def init_ui(self):
        """Initialize the user interface"""
        # Main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout()
        main_widget.setLayout(main_layout)
        
        # Create splitter for calculator and history
        splitter = QSplitter(Qt.Horizontal)
        
        # Calculator section
        calc_widget = QWidget()
        calc_layout = QVBoxLayout()
        calc_widget.setLayout(calc_layout)
        
        # Display
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setFont(QFont('Arial', 24))
        self.display.setMinimumHeight(60)
        self.display.setStyleSheet("""
            QLineEdit {
                background-color: #2b2b2b;
                color: #ffffff;
                border: 2px solid #3d3d3d;
                border-radius: 5px;
                padding: 10px;
            }
        """)
        calc_layout.addWidget(self.display)
        
        # Memory indicator
        self.memory_label = QLabel("Memory: 0")
        self.memory_label.setFont(QFont('Arial', 10))
        self.memory_label.setStyleSheet("color: #888888; padding: 5px;")
        calc_layout.addWidget(self.memory_label)
        
        # Button grid
        button_layout = QGridLayout()
        button_layout.setSpacing(5)
        
        # Button definitions: (text, row, col, rowspan, colspan, style_class)
        buttons = [
            # Memory and clear functions
            ('MC', 0, 0, 1, 1, 'memory'),
            ('MR', 0, 1, 1, 1, 'memory'),
            ('M+', 0, 2, 1, 1, 'memory'),
            ('M-', 0, 3, 1, 1, 'memory'),
            
            # Clear functions
            ('C', 1, 0, 1, 1, 'clear'),
            ('CE', 1, 1, 1, 1, 'clear'),
            ('⌫', 1, 2, 1, 1, 'clear'),
            ('÷', 1, 3, 1, 1, 'operator'),
            
            # Number pad and operators
            ('7', 2, 0, 1, 1, 'number'),
            ('8', 2, 1, 1, 1, 'number'),
            ('9', 2, 2, 1, 1, 'number'),
            ('×', 2, 3, 1, 1, 'operator'),
            
            ('4', 3, 0, 1, 1, 'number'),
            ('5', 3, 1, 1, 1, 'number'),
            ('6', 3, 2, 1, 1, 'number'),
            ('-', 3, 3, 1, 1, 'operator'),
            
            ('1', 4, 0, 1, 1, 'number'),
            ('2', 4, 1, 1, 1, 'number'),
            ('3', 4, 2, 1, 1, 'number'),
            ('+', 4, 3, 1, 1, 'operator'),
            
            ('±', 5, 0, 1, 1, 'number'),
            ('0', 5, 1, 1, 1, 'number'),
            ('.', 5, 2, 1, 1, 'number'),
            ('=', 5, 3, 1, 1, 'equals'),
        ]
        
        # Create buttons
        for btn_text, row, col, rowspan, colspan, style_class in buttons:
            button = QPushButton(btn_text)
            button.setMinimumHeight(60)
            button.setFont(QFont('Arial', 16, QFont.Bold))
            button.clicked.connect(lambda checked, text=btn_text: self.button_clicked(text))
            
            # Apply styles based on button type
            if style_class == 'number':
                button.setStyleSheet("""
                    QPushButton {
                        background-color: #4a4a4a;
                        color: white;
                        border: 1px solid #5a5a5a;
                        border-radius: 5px;
                    }
                    QPushButton:hover {
                        background-color: #5a5a5a;
                    }
                    QPushButton:pressed {
                        background-color: #3a3a3a;
                    }
                """)
            elif style_class == 'operator':
                button.setStyleSheet("""
                    QPushButton {
                        background-color: #ff9500;
                        color: white;
                        border: 1px solid #ffa520;
                        border-radius: 5px;
                    }
                    QPushButton:hover {
                        background-color: #ffaa30;
                    }
                    QPushButton:pressed {
                        background-color: #e68500;
                    }
                """)
            elif style_class == 'equals':
                button.setStyleSheet("""
                    QPushButton {
                        background-color: #34c759;
                        color: white;
                        border: 1px solid #44d769;
                        border-radius: 5px;
                    }
                    QPushButton:hover {
                        background-color: #44d769;
                    }
                    QPushButton:pressed {
                        background-color: #24b749;
                    }
                """)
            elif style_class == 'clear':
                button.setStyleSheet("""
                    QPushButton {
                        background-color: #d32f2f;
                        color: white;
                        border: 1px solid #e33f3f;
                        border-radius: 5px;
                    }
                    QPushButton:hover {
                        background-color: #e33f3f;
                    }
                    QPushButton:pressed {
                        background-color: #c31f1f;
                    }
                """)
            elif style_class == 'memory':
                button.setStyleSheet("""
                    QPushButton {
                        background-color: #2196f3;
                        color: white;
                        border: 1px solid #31a6ff;
                        border-radius: 5px;
                    }
                    QPushButton:hover {
                        background-color: #31a6ff;
                    }
                    QPushButton:pressed {
                        background-color: #1186e3;
                    }
                """)
            
            button_layout.addWidget(button, row, col, rowspan, colspan)
        
        calc_layout.addLayout(button_layout)
        
        # History section
        history_widget = QWidget()
        history_layout = QVBoxLayout()
        history_widget.setLayout(history_layout)
        
        # History title
        history_title = QLabel("Calculation History")
        history_title.setFont(QFont('Arial', 14, QFont.Bold))
        history_title.setStyleSheet("color: #ffffff; padding: 10px;")
        history_layout.addWidget(history_title)
        
        # History list
        self.history_list = QListWidget()
        self.history_list.setFont(QFont('Courier', 11))
        self.history_list.setStyleSheet("""
            QListWidget {
                background-color: #2b2b2b;
                color: #ffffff;
                border: 2px solid #3d3d3d;
                border-radius: 5px;
                padding: 5px;
            }
            QListWidget::item {
                padding: 8px;
                border-bottom: 1px solid #3d3d3d;
            }
            QListWidget::item:hover {
                background-color: #3d3d3d;
            }
            QListWidget::item:selected {
                background-color: #4d4d4d;
            }
        """)
        self.history_list.itemClicked.connect(self.history_item_clicked)
        history_layout.addWidget(self.history_list)
        
        # Clear history button
        clear_history_btn = QPushButton("Clear History")
        clear_history_btn.setFont(QFont('Arial', 11))
        clear_history_btn.setMinimumHeight(40)
        clear_history_btn.clicked.connect(self.clear_history)
        clear_history_btn.setStyleSheet("""
            QPushButton {
                background-color: #d32f2f;
                color: white;
                border: 1px solid #e33f3f;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #e33f3f;
            }
            QPushButton:pressed {
                background-color: #c31f1f;
            }
        """)
        history_layout.addWidget(clear_history_btn)
        
        # Add widgets to splitter
        splitter.addWidget(calc_widget)
        splitter.addWidget(history_widget)
        splitter.setSizes([400, 200])
        
        main_layout.addWidget(splitter)
        
        # Set main window style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
            }
            QWidget {
                background-color: #1e1e1e;
            }
        """)
        
        # Update display
        self.update_display()
    
    def button_clicked(self, text):
        """Handle button clicks"""
        if text.isdigit() or text == '.':
            self.current_input += text
        elif text == '±':
            if self.current_input:
                if self.current_input.startswith('-'):
                    self.current_input = self.current_input[1:]
                else:
                    self.current_input = '-' + self.current_input
        elif text == '⌫':
            self.current_input = self.current_input[:-1]
        elif text == 'C':
            self.current_input = ""
            self.result = 0
        elif text == 'CE':
            self.current_input = ""
        elif text in ['+', '-', '×', '÷']:
            if self.current_input:
                self.current_input += ' ' + text + ' '
        elif text == '=':
            self.calculate()
        elif text == 'MC':
            self.memory = 0
            self.update_memory_display()
        elif text == 'MR':
            self.current_input = str(self.memory)
        elif text == 'M+':
            if self.current_input:
                try:
                    self.memory += float(self.current_input)
                    self.update_memory_display()
                except:
                    pass
        elif text == 'M-':
            if self.current_input:
                try:
                    self.memory -= float(self.current_input)
                    self.update_memory_display()
                except:
                    pass
        
        self.update_display()
    
    def calculate(self):
        """Perform calculation"""
        if not self.current_input:
            return
        
        try:
            # Replace symbols for evaluation
            expression = self.current_input.replace('×', '*').replace('÷', '/')
            
            # Evaluate the expression
            result = eval(expression)
            
            # Add to history
            history_entry = f"{self.current_input} = {result}"
            self.history.append(history_entry)
            self.history_list.addItem(history_entry)
            
            # Update display
            self.result = result
            self.current_input = str(result)
            
        except ZeroDivisionError:
            self.current_input = "Error: Division by zero"
        except Exception as e:
            self.current_input = "Error: Invalid expression"
        
        self.update_display()
    
    def update_display(self):
        """Update the display with current input"""
        if self.current_input:
            self.display.setText(self.current_input)
        else:
            self.display.setText("0")
    
    def update_memory_display(self):
        """Update memory indicator"""
        self.memory_label.setText(f"Memory: {self.memory}")
    
    def history_item_clicked(self, item):
        """Handle clicking on history item"""
        text = item.text()
        # Extract the result from history entry
        if '=' in text:
            result = text.split('=')[1].strip()
            self.current_input = result
            self.update_display()
    
    def clear_history(self):
        """Clear calculation history"""
        self.history.clear()
        self.history_list.clear()
    
    def keyPressEvent(self, event):
        """Handle keyboard input"""
        key = event.key()
        
        # Number keys
        if Qt.Key_0 <= key <= Qt.Key_9:
            self.button_clicked(chr(key))
        # Operators
        elif key == Qt.Key_Plus:
            self.button_clicked('+')
        elif key == Qt.Key_Minus:
            self.button_clicked('-')
        elif key == Qt.Key_Asterisk:
            self.button_clicked('×')
        elif key == Qt.Key_Slash:
            self.button_clicked('÷')
        # Special keys
        elif key == Qt.Key_Period or key == Qt.Key_Comma:
            self.button_clicked('.')
        elif key == Qt.Key_Return or key == Qt.Key_Enter:
            self.button_clicked('=')
        elif key == Qt.Key_Backspace:
            self.button_clicked('⌫')
        elif key == Qt.Key_Escape:
            self.button_clicked('C')
        elif key == Qt.Key_Delete:
            self.button_clicked('CE')


def main():
    """Main application entry point"""
    app = QApplication(sys.argv)
    calculator = Calculator()
    calculator.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()

# Made with Bob
