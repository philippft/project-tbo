"""
main.py
Entry point for the Automata Theory Project.
"""

import tkinter as tk
from ui import AutomataApp

if __name__ == "__main__":
    root = tk.Tk()
    app = AutomataApp(root)
    
    # Ensure window is large enough
    root.minsize(900, 600)
    
    root.mainloop()