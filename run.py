#!/usr/bin/env python3
"""
Application launcher for Shoe Inventory Management System
This script provides a simple way to start the application with error handling
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox

def check_dependencies():
    """Check if all required dependencies are available"""
    missing_packages = []
    
    try:
        import barcode
    except ImportError:
        missing_packages.append("python-barcode")
    
    try:
        from PIL import Image
    except ImportError:
        missing_packages.append("Pillow")
    
    return missing_packages

def check_files():
    """Check if all required files are present"""
    required_files = [
        "main.py",
        "database.py", 
        "barcode_generator.py"
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    return missing_files

def show_error_dialog(title, message):
    """Show error dialog with installation instructions"""
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    messagebox.showerror(title, message)
    root.destroy()

def main():
    """Main launcher function"""
    print("Starting Shoe Inventory Management System...")
    
    # Check for missing files
    missing_files = check_files()
    if missing_files:
        error_msg = f"Missing required files:\n" + "\n".join(missing_files)
        error_msg += "\n\nPlease ensure all project files are in the current directory."
        print(f"Error: {error_msg}")
        show_error_dialog("Missing Files", error_msg)
        return False
    
    # Check for missing dependencies
    missing_packages = check_dependencies()
    if missing_packages:
        error_msg = f"Missing required packages:\n" + "\n".join(missing_packages)
        error_msg += "\n\nTo install missing packages, run:\n"
        error_msg += f"pip install {' '.join(missing_packages)}"
        error_msg += "\n\nOr run: python setup.py"
        print(f"Error: {error_msg}")
        show_error_dialog("Missing Dependencies", error_msg)
        return False
    
    # Try to import and run the main application
    try:
        print("Loading application...")
        from main import ShoeInventoryApp
        
        # Create and run the application
        root = tk.Tk()
        app = ShoeInventoryApp(root)
        
        print("Application started successfully!")
        print("Close this terminal window to exit the application.")
        
        root.mainloop()
        
        print("Application closed.")
        return True
        
    except ImportError as e:
        error_msg = f"Failed to import application modules:\n{str(e)}"
        error_msg += "\n\nPlease check that all project files are present and dependencies are installed."
        print(f"Error: {error_msg}")
        show_error_dialog("Import Error", error_msg)
        return False
        
    except Exception as e:
        error_msg = f"An unexpected error occurred:\n{str(e)}"
        error_msg += "\n\nPlease check the console for more details."
        print(f"Error: {error_msg}")
        show_error_dialog("Application Error", error_msg)
        return False

if __name__ == "__main__":
    success = main()
    if not success:
        print("\nSetup Information:")
        print("1. Run 'python setup.py' to install dependencies and set up the environment")
        print("2. Ensure all project files are in the same directory")
        print("3. Check that Python 3.7+ is installed")
        input("\nPress Enter to exit...")
        sys.exit(1)