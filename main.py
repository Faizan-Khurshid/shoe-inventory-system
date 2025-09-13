import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
from datetime import datetime
import os
from barcode_generator import BarcodeGenerator
from database import DatabaseManager

class ShoeInventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Shoe Inventory Management System")
        self.root.geometry("800x600")
        
        # Initialize database and barcode generator
        self.db = DatabaseManager()
        self.barcode_gen = BarcodeGenerator()
        
        self.setup_ui()
        self.refresh_inventory()
        
    def setup_ui(self):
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
        
        # Inventory Tab
        self.inventory_frame = ttk.Frame(notebook)
        notebook.add(self.inventory_frame, text="Inventory")
        self.setup_inventory_tab()
        
        # Sales Tab
        self.sales_frame = ttk.Frame(notebook)
        notebook.add(self.sales_frame, text="Sales Report")
        self.setup_sales_tab()
    
    def setup_add_tab(self):
        # Title
        title_label = ttk.Label(self.add_frame, text="Add New Shoe", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Info label
        info_label = ttk.Label(self.add_frame, text="Note: Prices will be set during sales", 
                              font=("Arial", 10), foreground="blue")
        info_label.pack(pady=5)
        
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
        
        # Buttons
        button_frame = ttk.Frame(self.add_frame)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Generate Barcode & Add to Inventory", 
                  command=self.add_shoe).pack(side=tk.LEFT, padx=10)
        ttk.Button(button_frame, text="Clear Form", 
                  command=self.clear_form).pack(side=tk.LEFT, padx=10)
    
    def setup_scan_tab(self):
        # Title
        title_label = ttk.Label(self.scan_frame, text="Scan Barcode & Process Sale", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Barcode input
        input_frame = ttk.Frame(self.scan_frame)
        input_frame.pack(pady=20)
        
        ttk.Label(input_frame, text="Barcode:").pack(side=tk.LEFT)
        self.barcode_entry = ttk.Entry(input_frame, width=30, font=("Arial", 12))
        self.barcode_entry.pack(side=tk.LEFT, padx=10)
        self.barcode_entry.bind('<Return>', lambda e: self.scan_barcode())
        
        ttk.Button(input_frame, text="Scan", command=self.scan_barcode).pack(side=tk.LEFT, padx=10)
        
        # Sale price input frame
        price_frame = ttk.Frame(self.scan_frame)
        price_frame.pack(pady=15)
        
        ttk.Label(price_frame, text="Sale Price ($):", font=("Arial", 12, "bold")).pack(side=tk.LEFT)
        self.price_entry = ttk.Entry(price_frame, width=15, font=("Arial", 12))
        self.price_entry.pack(side=tk.LEFT, padx=10)
        self.price_entry.bind('<Return>', lambda e: self.process_sale() if self.sale_button['state'] == 'normal' else None)
        
        # Result frame
        self.result_frame = ttk.LabelFrame(self.scan_frame, text="Shoe Information", padding=20)
        self.result_frame.pack(pady=20, padx=50, fill=tk.BOTH)
        
        self.result_text = tk.Text(self.result_frame, height=10, width=60, state=tk.DISABLED)
        self.result_text.pack()
        
        # Sale button
        self.sale_button = ttk.Button(self.scan_frame, text="Process Sale", 
                                     command=self.process_sale, state=tk.DISABLED)
        self.sale_button.pack(pady=10)
        
        self.current_shoe = None
    
    def setup_inventory_tab(self):
        # Title
        title_label = ttk.Label(self.inventory_frame, text="Current Inventory", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Info label
        info_label = ttk.Label(self.inventory_frame, text="No prices shown - prices are set during sales", 
                              font=("Arial", 10), foreground="blue")
        info_label.pack(pady=5)
        
        # Refresh button
        ttk.Button(self.inventory_frame, text="Refresh", command=self.refresh_inventory).pack(pady=5)
        
        # Treeview for inventory - NO PRICE COLUMN
        columns = ("ID", "Brand", "Model", "Size", "Color", "Stock")
        self.inventory_tree = ttk.Treeview(self.inventory_frame, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.inventory_tree.heading(col, text=col)
            self.inventory_tree.column(col, width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(self.inventory_frame, orient=tk.VERTICAL, command=self.inventory_tree.yview)
        self.inventory_tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack treeview and scrollbar
        tree_frame = ttk.Frame(self.inventory_frame)
        tree_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        self.inventory_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def setup_sales_tab(self):
        # Title
        title_label = ttk.Label(self.sales_frame, text="Sales Report", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Summary frame
        summary_frame = ttk.LabelFrame(self.sales_frame, text="Summary", padding=10)
        summary_frame.pack(pady=10, padx=20, fill=tk.X)
        
        self.summary_label = ttk.Label(summary_frame, text="", font=("Arial", 12))
        self.summary_label.pack()
        
        # Refresh button
        ttk.Button(self.sales_frame, text="Refresh Report", command=self.refresh_sales).pack(pady=5)
        
        # Sales list
        sales_columns = ("Date", "Brand", "Model", "Size", "Color", "Sale Price")
        self.sales_tree = ttk.Treeview(self.sales_frame, columns=sales_columns, show="headings", height=12)
        
        for col in sales_columns:
            self.sales_tree.heading(col, text=col)
            self.sales_tree.column(col, width=120)
        
        # Scrollbar for sales
        sales_scrollbar = ttk.Scrollbar(self.sales_frame, orient=tk.VERTICAL, command=self.sales_tree.yview)
        self.sales_tree.configure(yscrollcommand=sales_scrollbar.set)
        
        # Pack sales treeview
        sales_tree_frame = ttk.Frame(self.sales_frame)
        sales_tree_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        self.sales_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sales_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.refresh_sales()
    
    def add_shoe(self):
        try:
            # Validate inputs
            brand = self.entries["brand"].get().strip()
            model = self.entries["model"].get().strip()
            size = self.entries["size"].get().strip()
            color = self.entries["color"].get().strip()
            stock = int(self.entries["stock"].get())
            
            if not all([brand, model, size, color]):
                messagebox.showerror("Error", "Please fill in all fields")
                return
            
            if stock <= 0:
                messagebox.showerror("Error", "Stock must be a positive number")
                return
            
            # Add to database (no price)
            shoe_id = self.db.add_shoe(brand, model, size, color, stock)
            
            # Generate barcode
            barcode_file = self.barcode_gen.generate_barcode(shoe_id)
            
            messagebox.showinfo("Success", 
                              f"Shoe added successfully!\nShoe ID: {shoe_id}\nBarcode saved as: {barcode_file}")
            
            # Clear form and refresh inventory
            self.clear_form()
            self.refresh_inventory()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number for stock")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def clear_form(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)
    
    def scan_barcode(self):
        barcode = self.barcode_entry.get().strip()
        if not barcode:
            messagebox.showerror("Error", "Please enter a barcode")
            return
        
        try:
            shoe_id = int(barcode)
            shoe = self.db.get_shoe(shoe_id)
            
            if shoe:
                self.current_shoe = shoe
                
                # Display shoe information (no price shown)
                info = f"""
Shoe ID: {shoe['id']}
Brand: {shoe['brand']}
Model: {shoe['model']}
Size: {shoe['size']}
Color: {shoe['color']}
Current Stock: {shoe['stock']}

Enter sale price and click "Process Sale" to complete the transaction.
                """
                
                self.result_text.config(state=tk.NORMAL)
                self.result_text.delete(1.0, tk.END)
                self.result_text.insert(tk.END, info)
                self.result_text.config(state=tk.DISABLED)
                
                # Enable sale button and focus on price entry if stock available
                if shoe['stock'] > 0:
                    self.sale_button.config(state=tk.NORMAL)
                    self.price_entry.focus()  # Focus on price entry for quick input
                else:
                    self.sale_button.config(state=tk.DISABLED)
                    messagebox.showwarning("Warning", "This item is out of stock!")
            else:
                messagebox.showerror("Error", "Barcode not found in inventory")
                self.current_shoe = None
                self.sale_button.config(state=tk.DISABLED)
                
        except ValueError:
            messagebox.showerror("Error", "Invalid barcode format")
    
    def process_sale(self):
        if not self.current_shoe:
            messagebox.showerror("Error", "Please scan a barcode first")
            return
        
        if self.current_shoe['stock'] <= 0:
            messagebox.showerror("Error", "Item is out of stock")
            return
        
        try:
            # Get sale price from input field
            sale_price_text = self.price_entry.get().strip()
            if not sale_price_text:
                messagebox.showerror("Error", "Please enter a sale price")
                return
                
            sale_price = float(sale_price_text)
            
            if sale_price <= 0:
                messagebox.showerror("Error", "Please enter a valid sale price greater than 0")
                return
            
            # Process the sale with the specified price
            self.db.process_sale(self.current_shoe['id'], sale_price)
            
            messagebox.showinfo("Success", 
                              f"Sale processed successfully!\n\n"
                              f"Item: {self.current_shoe['brand']} {self.current_shoe['model']}\n"
                              f"Size: {self.current_shoe['size']}\n"
                              f"Sale Price: ${sale_price:.2f}")
            
            # Clear the scan area
            self.barcode_entry.delete(0, tk.END)
            self.price_entry.delete(0, tk.END)
            self.result_text.config(state=tk.NORMAL)
            self.result_text.delete(1.0, tk.END)
            self.result_text.config(state=tk.DISABLED)
            self.sale_button.config(state=tk.DISABLED)
            self.current_shoe = None
            
            # Refresh inventory and sales
            self.refresh_inventory()
            self.refresh_sales()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid numeric sale price")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def refresh_inventory(self):
        # Clear existing items
        for item in self.inventory_tree.get_children():
            self.inventory_tree.delete(item)
        
        # Fetch and display inventory (no prices)
        shoes = self.db.get_all_shoes()
        for shoe in shoes:
            self.inventory_tree.insert("", tk.END, values=(
                shoe['id'], shoe['brand'], shoe['model'], 
                shoe['size'], shoe['color'], shoe['stock']
            ))
    
    def refresh_sales(self):
        # Clear existing items
        for item in self.sales_tree.get_children():
            self.sales_tree.delete(item)
        
        # Fetch and display sales
        sales = self.db.get_sales_report()
        total_sales = 0
        total_revenue = 0
        
        for sale in sales:
            self.sales_tree.insert("", tk.END, values=(
                sale['sale_date'], sale['brand'], sale['model'],
                sale['size'], sale['color'], f"${sale['price']:.2f}"
            ))
            total_sales += 1
            total_revenue += sale['price']
        
        # Update summary
        if total_sales > 0:
            avg_sale = total_revenue / total_sales
            summary_text = f"Total Sales: {total_sales} | Total Revenue: ${total_revenue:.2f} | Average Sale: ${avg_sale:.2f}"
        else:
            summary_text = "No sales recorded yet"
        self.summary_label.config(text=summary_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = ShoeInventoryApp(root)
    root.mainloop()