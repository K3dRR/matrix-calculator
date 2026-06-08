import tkinter as tk
from src.gui.main_window import MatrixCalculatorApp

def main():
    root = tk.Tk()
    app = MatrixCalculatorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()