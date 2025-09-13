import sqlite3
from datetime import datetime
import os

class DatabaseManager:
    def __init__(self, db_path="shoe_inventory.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the database with required tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create shoes table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS shoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                brand TEXT NOT NULL,
                model TEXT NOT NULL,
                size TEXT NOT NULL,
                color TEXT NOT NULL,
                stock INTEGER NOT NULL,
                created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create sales table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sales (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                shoe_id INTEGER NOT NULL,
                sale_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                price REAL NOT NULL,
                FOREIGN KEY (shoe_id) REFERENCES shoes (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_shoe(self, brand, model, size, color, stock):
        """Add a new shoe to the inventory"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO shoes (brand, model, size, color, stock)
            VALUES (?, ?, ?, ?, ?)
        ''', (brand, model, size, color, stock))
        
        shoe_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return shoe_id
    
    def get_shoe(self, shoe_id):
        """Get shoe details by ID"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # This allows us to access columns by name
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM shoes WHERE id = ?', (shoe_id,))
        shoe = cursor.fetchone()
        
        conn.close()
        
        if shoe:
            return dict(shoe)
        return None
    
    def get_all_shoes(self):
        """Get all shoes in the inventory"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM shoes ORDER BY brand, model, size')
        shoes = cursor.fetchall()
        
        conn.close()
        
        return [dict(shoe) for shoe in shoes]
    
    def update_stock(self, shoe_id, new_stock):
        """Update stock quantity for a shoe"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('UPDATE shoes SET stock = ? WHERE id = ?', (new_stock, shoe_id))
        
        conn.commit()
        conn.close()
    
    def process_sale(self, shoe_id, sale_price):
        """Process a sale - record the sale and decrease stock"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            # Start transaction
            cursor.execute('BEGIN TRANSACTION')
            
            # Get current shoe details
            cursor.execute('SELECT stock FROM shoes WHERE id = ?', (shoe_id,))
            result = cursor.fetchone()
            
            if not result:
                raise Exception("Shoe not found")
            
            current_stock = result[0]
            
            if current_stock <= 0:
                raise Exception("Shoe is out of stock")
            
            # Record the sale with the provided sale price
            cursor.execute('''
                INSERT INTO sales (shoe_id, price, sale_date)
                VALUES (?, ?, ?)
            ''', (shoe_id, sale_price, datetime.now()))
            
            # Decrease stock
            new_stock = current_stock - 1
            cursor.execute('UPDATE shoes SET stock = ? WHERE id = ?', (new_stock, shoe_id))
            
            # Commit transaction
            conn.commit()
            
        except Exception as e:
            # Rollback on error
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def get_sales_report(self):
        """Get sales report with shoe details"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT 
                s.sale_date,
                sh.brand,
                sh.model,
                sh.size,
                sh.color,
                s.price
            FROM sales s
            JOIN shoes sh ON s.shoe_id = sh.id
            ORDER BY s.sale_date DESC
        ''')
        
        sales = cursor.fetchall()
        conn.close()
        
        return [dict(sale) for sale in sales]
    
    def get_low_stock_items(self, threshold=5):
        """Get items with low stock"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM shoes WHERE stock <= ? ORDER BY stock ASC', (threshold,))
        low_stock_items = cursor.fetchall()
        
        conn.close()
        
        return [dict(item) for item in low_stock_items]
    
    def get_sales_summary(self):
        """Get sales summary statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Total sales and revenue
        cursor.execute('''
            SELECT 
                COUNT(*) as total_sales,
                SUM(price) as total_revenue,
                AVG(price) as average_sale
            FROM sales
        ''')
        
        summary = cursor.fetchone()
        
        # Sales by brand
        cursor.execute('''
            SELECT 
                sh.brand,
                COUNT(*) as sales_count,
                SUM(s.price) as revenue
            FROM sales s
            JOIN shoes sh ON s.shoe_id = sh.id
            GROUP BY sh.brand
            ORDER BY sales_count DESC
        ''')
        
        brand_sales = cursor.fetchall()
        
        conn.close()
        
        return {
            'total_sales': summary[0] if summary[0] else 0,
            'total_revenue': summary[1] if summary[1] else 0,
            'average_sale': summary[2] if summary[2] else 0,
            'brand_sales': brand_sales
        }
    
    def search_shoes(self, search_term):
        """Search shoes by brand, model, or color"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        search_pattern = f"%{search_term}%"
        cursor.execute('''
            SELECT * FROM shoes 
            WHERE brand LIKE ? OR model LIKE ? OR color LIKE ?
            ORDER BY brand, model
        ''', (search_pattern, search_pattern, search_pattern))
        
        shoes = cursor.fetchall()
        conn.close()
        
        return [dict(shoe) for shoe in shoes]
    
    def delete_shoe(self, shoe_id):
        """Delete a shoe from inventory (use with caution)"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Check if there are any sales for this shoe
        cursor.execute('SELECT COUNT(*) FROM sales WHERE shoe_id = ?', (shoe_id,))
        sales_count = cursor.fetchone()[0]
        
        if sales_count > 0:
            raise Exception("Cannot delete shoe with existing sales records")
        
        cursor.execute('DELETE FROM shoes WHERE id = ?', (shoe_id,))
        deleted_rows = cursor.rowcount
        
        conn.commit()
        conn.close()
        
        return deleted_rows > 0
    
    def backup_database(self, backup_path=None):
        """Create a backup of the database"""
        if backup_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = f"shoe_inventory_backup_{timestamp}.db"
        
        # Simple file copy backup
        import shutil
        shutil.copy2(self.db_path, backup_path)
        
        return backup_path