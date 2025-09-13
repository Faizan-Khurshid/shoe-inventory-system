#!/usr/bin/env python3
"""
Simple UI test to verify the forms are working correctly
Run this to test the UI without database dependencies
"""

import tkinter as tk
from tkinter import ttk

class UITest:
    def __init__(self, root):
        self.root = root
        self.root.title("Shoe Inventory UI Test")
        self.root.geometry("800x600")
        
        # Create notebook for tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Add Shoe Tab
        self.add_frame = ttk.Frame(notebook)
        notebook.add(self.add_frame, text="Add Shoe")
        self.setup_add_tab()
        
        # Scan Tab
        self.scan_frame = ttk.Frame(notebook)
        notebook.add(self.scan_frame, text="Scan & Sale")
        self.setup_scan_tab()
    
    def setup_add_tab(self):
        # Title
        title_label = ttk.Label(self.add_frame, text="Add New Shoe", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Form frame
        form_frame = ttk.Frame(self.add_frame)
        form_frame.pack(pady=20, padx=50, fill=tk.X)
        
        # Shoe details - NO PRICE FIELD
        fields = [
            ("Brand:", "brand"),
            ("Model:", "model"),
            ("Size:", "size"),
            ("Color:", "color"),
            ("Initial Stock:", "stock")
        ]
        
        self.entries = {}
        for i, (label_text, field_name) in enumerate(fields):
            ttk.Label(form_frame, text=label_text).grid(row=i, column=0, sticky=tk.W, pady=5)
            entry = ttk.Entry(form_frame, width=30)
            entry.grid(row=i, column=1, padx=10, pady=5)
            self.entries[field_name] = entry
        
        # Test button
        ttk.Button(self.add_frame, text="Test Add Shoe", command=self.test_add).pack(pady=20)
    
    def setup_scan_tab(self):
        # Title
        title_label = ttk.Label(self.scan_frame, text="Scan Barcode", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Barcode input
        input_frame = ttk.Frame(self.scan_frame)
        input_frame.pack(pady=20)
        
        ttk.Label(input_frame, text="Barcode:").pack(side=tk.LEFT)
        self.barcode_entry = ttk.Entry(input_frame, width=30, font=("Arial", 12))
        self.barcode_entry.pack(side=tk.LEFT, padx=10)
        
        ttk.Button(input_frame, text="Scan", command=self.test_scan).pack(side=tk.LEFT, padx=10)
        
        # Sale price input - THIS SHOULD BE VISIBLE
        price_frame = ttk.Frame(self.scan_frame)
        price_frame.pack(pady=10)
        
        ttk.Label(price_frame, text="Sale Price ($):").pack(side=tk.LEFT)
        self.price_entry = ttk.Entry(price_frame, width=15, font=("Arial", 12))
        self.price_entry.pack(side=tk.LEFT, padx=10)
        
        # Result frame
        self.result_frame = ttk.LabelFrame(self.scan_frame, text="Shoe Information", padding=20)
        self.result_frame.pack(pady=20, padx=50, fill=tk.BOTH)
        
        self.result_text = tk.Text(self.result_frame, height=6, width=60, state=tk.DISABLED)
        self.result_text.pack()
        
        # Sale button
        self.sale_button = ttk.Button(self.scan_frame, text="Process Sale", command=self.test_sale)
        self.sale_button.pack(pady=10)
    
    def test_add(self):
        print("=== ADD SHOE TEST ===")
        for field, entry in self.entries.items():
            value = entry.get()
            print(f"{field}: {value}")
        print("Note: NO PRICE FIELD should be present")
        print()
    
    def test_scan(self):
        barcode = self.barcode_entry.get()
        print(f"=== SCAN TEST ===")
        print(f"Barcode: {barcode}")
        
        # Show sample shoe info
        info = f"""
Shoe ID: {barcode}
Brand: Nike
Model: Air Max
Size: 10
Color: Black
Current Stock: 5
        """
        
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, info)
        self.result_text.config(state=tk.DISABLED)
        print("Shoe info displayed")
        print()
    
    def test_sale(self):
        barcode = self.barcode_entry.get()
        price = self.price_entry.get()
        print(f"=== SALE TEST ===")
        print(f"Barcode: {barcode}")
        print(f"Sale Price: ${price}")
        print("Sale would be processed with this price")
        print()

if __name__ == "__main__":
    root = tk.Tk()
    app = UITest(root)
    print("UI Test Started")
    print("Check that:")
    print("1. Add Shoe tab has NO PRICE field")
    print("2. Scan & Sale tab HAS a Sale Price input field")
    print("3. Test the buttons to verify console output")
    print()
    root.mainloop()