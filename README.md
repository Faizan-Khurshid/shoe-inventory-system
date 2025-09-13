# Shoe Inventory Management System

A simple Python-based inventory management system for shoes with barcode generation and scanning capabilities.

## Features

- **Add Shoes**: Enter shoe details and automatically generate barcodes
- **Barcode Generation**: Create printable barcodes for inventory items
- **Barcode Scanning**: Scan barcodes to view item details and process sales
- **Inventory Management**: Track stock levels and view current inventory
- **Sales Tracking**: Record sales and generate sales reports
- **SQLite Database**: Lightweight database for data storage

## Requirements

- Python 3.7 or higher
- tkinter (usually comes with Python)
- Required packages (see requirements.txt)

## Installation

1. **Clone or download the project files**
   ```bash
   # Create project directory
   mkdir shoe_inventory
   cd shoe_inventory
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

## Project Structure

```
shoe_inventory/
├── main.py              # Main application with GUI
├── database.py          # Database operations and management
├── barcode_generator.py # Barcode generation functionality
├── requirements.txt     # Python package dependencies
├── shoe_inventory.db    # SQLite database (created automatically)
└── barcodes/           # Generated barcode images (created automatically)
```

## Usage Guide

### 1. Adding New Shoes

1. Go to the **"Add Shoe"** tab
2. Fill in all required fields:
   - Brand (e.g., Nike, Adidas)
   - Model (e.g., Air Max, Ultraboost)
   - Size (e.g., 8.5, 10, 11)
   - Color (e.g., Black, White, Red)
   - Price (in dollars)
   - Initial Stock (number of units)
3. Click **"Generate Barcode & Add to Inventory"**
4. The system will create a barcode image and add the shoe to the database

### 2. Scanning Barcodes

1. Go to the **"Scan & Sale"** tab
2. Enter the barcode number in the input field (or use a barcode scanner)
3. Press Enter or click **"Scan"**
4. The system will display shoe information
5. Click **"Process Sale"** to record a sale and reduce inventory

### 3. Viewing Inventory

1. Go to the **"Inventory"** tab
2. View all shoes with their current stock levels
3. Click **"Refresh"** to update the display

### 4. Sales Reports

1. Go to the **"Sales Report"** tab
2. View all sales transactions
3. See summary statistics (total sales and revenue)
4. Click **"Refresh Report"** to update the data

## Barcode System

- Barcodes are generated using Code128 format
- Each shoe gets a unique ID that serves as the barcode
- Barcode images are saved in the `barcodes/` directory
- Images are high-quality and suitable for printing

## Database Schema

### Shoes Table
- `id`: Primary key (auto-increment)
- `brand`: Shoe brand name
- `model`: Shoe model name
- `size`: Shoe size
- `color`: Shoe color
- `price`: Shoe price
- `stock`: Current stock quantity
- `created_date`: When the shoe was added

### Sales Table
- `id`: Primary key (auto-increment)
- `shoe_id`: Foreign key to shoes table
- `sale_date`: When the sale occurred
- `price`: Sale price

## Customization

### Adding New Input Fields

To add new configurable inputs for shoes:

1. **Update the database schema** in `database.py`:
   ```python
   # Add new column to CREATE TABLE statement
   new_field TEXT,
   ```

2. **Update the GUI** in `main.py`:
   ```python
   # Add to fields list in setup_add_tab()
   ("New Field:", "new_field"),
   ```

3. **Update database methods** to handle the new field

### Barcode Customization

Modify `barcode_generator.py` to change:
- Barcode format (Code128, Code39, EAN13, etc.)
- Image size and quality
- Text formatting
- Output directory

## Barcode Scanner Integration

The system accepts barcode input through:
- Manual typing in the input field
- USB barcode scanners (act like keyboard input)
- Most standard barcode scanners work without additional setup

## Troubleshooting

### Common Issues

1. **"No module named 'barcode'"**
   - Install required packages: `pip install python-barcode`

2. **Database errors**
   - Check if `shoe_inventory.db` file has proper permissions
   - Try deleting the database file to recreate it

3. **Barcode images not generating**
   - Ensure the `barcodes/` directory is writable
   - Check if Pillow is installed: `pip install Pillow`

4. **GUI not appearing**
   - Ensure tkinter is installed (usually comes with Python)
   - On Linux: `sudo apt-get install python3-tk`

### Data Backup

To backup your data:
```python
from database import DatabaseManager
db = DatabaseManager()
backup_path = db.backup_database()
print(f"Backup saved to: {backup_path}")
```

## Future Enhancements

Potential improvements for the system:
- Product images and photos
- Multiple locations/warehouses
- Supplier management
- Purchase order tracking
- Advanced reporting and analytics
- Web-based interface
- Multi-user support
- Integration with accounting systems

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments for implementation details
3. Modify the code as needed for your specific requirements

## License

This project is provided as-is for educational and business use. Feel free to modify and adapt it to your needs.