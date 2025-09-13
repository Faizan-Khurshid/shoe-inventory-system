#!/usr/bin/env python3
"""
Setup script for Shoe Inventory Management System
This script helps set up the environment and install dependencies
"""

import os
import sys
import subprocess
import sqlite3
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Error: Python 3.7 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_requirements():
    """Install required packages"""
    print("\n📦 Installing required packages...")
    
    requirements = [
        "python-barcode==0.15.1",
        "Pillow==10.0.1"
    ]
    
    for package in requirements:
        try:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✅ {package} installed successfully")
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {package}")
            return False
    
    return True

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    
    directories = ["barcodes", "backups"]
    
    for directory in directories:
        try:
            os.makedirs(directory, exist_ok=True)
            print(f"✅ Created directory: {directory}")
        except Exception as e:
            print(f"❌ Failed to create directory {directory}: {e}")
            return False
    
    return True

def test_database():
    """Test database creation and basic operations"""
    print("\n🗄️ Testing database functionality...")
    
    try:
        # Import and test database module
        from database import DatabaseManager
        
        db = DatabaseManager("test_inventory.db")
        
        # Add a test shoe
        test_id = db.add_shoe("Test Brand", "Test Model", "10", "Black", 99.99, 5)
        print(f"✅ Test shoe added with ID: {test_id}")
        
        # Retrieve the test shoe
        shoe = db.get_shoe(test_id)
        if shoe:
            print("✅ Database read operation successful")
        
        # Clean up test database
        os.remove("test_inventory.db")
        print("✅ Database test completed successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

def test_barcode_generation():
    """Test barcode generation functionality"""
    print("\n📊 Testing barcode generation...")
    
    try:
        from barcode_generator import BarcodeGenerator
        
        # Create test barcode generator
        bg = BarcodeGenerator("test_barcodes")
        
        # Generate a test barcode
        barcode_path = bg.generate_barcode(12345, "Test Shoe")
        
        if os.path.exists(barcode_path):
            print(f"✅ Test barcode generated: {barcode_path}")
            
            # Clean up
            os.remove(barcode_path)
            os.rmdir("test_barcodes")
            print("✅ Barcode test completed successfully")
            return True
        else:
            print("❌ Barcode file was not created")
            return False
            
    except Exception as e:
        print(f"❌ Barcode test failed: {e}")
        return False

def test_gui():
    """Test GUI functionality"""
    print("\n🖥️ Testing GUI functionality...")
    
    try:
        import tkinter as tk
        
        # Create a simple test window
        root = tk.Tk()
        root.title("GUI Test")
        root.geometry("200x100")
        
        # Destroy immediately after creation
        root.destroy()
        
        print("✅ GUI (tkinter) is working correctly")
        return True
        
    except Exception as e:
        print(f"❌ GUI test failed: {e}")
        print("You may need to install tkinter:")
        print("  Ubuntu/Debian: sudo apt-get install python3-tk")
        print("  CentOS/RHEL: sudo yum install tkinter")
        return False

def create_sample_data():
    """Create some sample data for testing"""
    print("\n📝 Creating sample data...")
    
    try:
        from database import DatabaseManager
        from barcode_generator import BarcodeGenerator
        
        db = DatabaseManager()
        bg = BarcodeGenerator()
        
        sample_shoes = [
            ("Nike", "Air Max 90", "9", "White", 10),
            ("Adidas", "Ultraboost 22", "10", "Black", 8),
            ("Converse", "Chuck Taylor", "8.5", "Red", 15),
            ("Vans", "Old Skool", "11", "Blue", 12),
            ("New Balance", "990v5", "9.5", "Gray", 6)
        ]
        
        print("Adding sample shoes and generating barcodes...")
        for brand, model, size, color, stock in sample_shoes:
            shoe_id = db.add_shoe(brand, model, size, color, stock)
            bg.generate_barcode(shoe_id, f"{brand} {model}")
            print(f"  ✅ Added: {brand} {model} (ID: {shoe_id})")
        
        print("✅ Sample data created successfully")
        return True
        
    except Exception as e:
        print(f"❌ Failed to create sample data: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 Shoe Inventory Management System Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("\n❌ Setup failed during package installation")
        sys.exit(1)
    
    # Create directories
    if not create_directories():
        print("\n❌ Setup failed during directory creation")
        sys.exit(1)
    
    # Test database
    if not test_database():
        print("\n❌ Setup failed during database testing")
        sys.exit(1)
    
    # Test barcode generation
    if not test_barcode_generation():
        print("\n❌ Setup failed during barcode testing")
        sys.exit(1)
    
    # Test GUI
    if not test_gui():
        print("\n❌ Setup failed during GUI testing")
        sys.exit(1)
    
    # Ask if user wants sample data
    print("\n" + "=" * 50)
    response = input("Would you like to create sample data for testing? (y/n): ").lower().strip()
    
    if response in ['y', 'yes']:
        create_sample_data()
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("\nTo start the application, run:")
    print("  python main.py")
    print("\nFiles created:")
    print("  - shoe_inventory.db (database)")
    print("  - barcodes/ (barcode images)")
    print("  - backups/ (database backups)")
    
    if response in ['y', 'yes']:
        print("\nSample shoes have been added to get you started!")
        print("Check the 'Inventory' tab to see them.")

if __name__ == "__main__":
    main()