"""
Configuration file for Shoe Inventory Management System
Modify these settings to customize the application behavior
"""

# Database Configuration
DATABASE_CONFIG = {
    'db_name': 'shoe_inventory.db',
    'backup_dir': 'backups',
    'auto_backup': True,
    'backup_interval_days': 7
}

# Barcode Configuration
BARCODE_CONFIG = {
    'output_dir': 'barcodes',
    'barcode_type': 'code128',  # code128, code39, ean13
    'image_format': 'PNG',      # PNG, JPEG
    'module_width': 0.2,        # Width of individual barcode bars
    'module_height': 15.0,      # Height of barcode bars
    'quiet_zone': 6.5,          # Blank space around barcode
    'font_size': 10,            # Text font size
    'text_distance': 5.0,       # Distance between barcode and text
    'background_color': 'white',
    'foreground_color': 'black',
    'include_checksum': True,
    'add_shoe_info_text': True  # Include shoe brand/model in barcode text
}

# UI Configuration
UI_CONFIG = {
    'window_title': 'Shoe Inventory Management System',
    'window_size': '800x600',
    'theme': 'default',  # default, clam, alt, classic
    'font_family': 'Arial',
    'font_size': 10,
    'show_tooltips': True,
    'auto_refresh_interval': 30  # seconds (0 to disable)
}

# Inventory Configuration
INVENTORY_CONFIG = {
    'low_stock_threshold': 5,    # Alert when stock is below this number
    'show_low_stock_warnings': True,
    'auto_generate_ids': True,   # Auto-generate shoe IDs
    'id_prefix': '',             # Prefix for shoe IDs (e.g., 'SH')
    'allow_negative_stock': False,
    'track_supplier_info': False  # Enable supplier tracking (future feature)
}

# Sales Configuration
SALES_CONFIG = {
    'require_sale_confirmation': True,
    'apply_tax': False,
    'tax_rate': 0.08,  # 8% tax rate
    'currency_symbol': '$',
    'track_payment_method': False,  # Enable payment method tracking
    'allow_partial_payments': False
}

# Printing Configuration
PRINTING_CONFIG = {
    'default_printer': None,     # None for system default
    'barcode_label_size': 'small',  # small, medium, large
    'print_shoe_info': True,     # Include shoe details on barcode label
    'copies_per_barcode': 1,     # Default number of copies to print
    'page_margins': {
        'top': 10,
        'bottom': 10,
        'left': 10,
        'right': 10
    }
}

# Backup Configuration
BACKUP_CONFIG = {
    'auto_backup_on_startup': True,
    'auto_backup_on_exit': True,
    'max_backup_files': 10,      # Keep only this many backup files
    'backup_format': 'sqlite',   # sqlite, csv, json
    'include_images': False      # Include barcode images in backup
}

# Security Configuration (for future enhancements)
SECURITY_CONFIG = {
    'enable_user_login': False,
    'password_required': False,
    'session_timeout': 3600,     # seconds
    'log_user_actions': False,
    'encrypt_database': False
}

# Logging Configuration
LOGGING_CONFIG = {
    'enable_logging': True,
    'log_level': 'INFO',         # DEBUG, INFO, WARNING, ERROR
    'log_file': 'inventory.log',
    'max_log_size': 10,          # MB
    'log_rotation': True,
    'console_output': True
}

# Feature Flags (enable/disable features)
FEATURE_FLAGS = {
    'enable_barcode_scanning': True,
    'enable_reports': True,
    'enable_data_export': True,
    'enable_product_images': False,    # Future feature
    'enable_multi_location': False,    # Future feature
    'enable_supplier_management': False,  # Future feature
    'enable_purchase_orders': False,   # Future feature
    'enable_web_interface': False      # Future feature
}

# Data Validation Rules
VALIDATION_RULES = {
    'brand_max_length': 50,
    'model_max_length': 50,
    'color_max_length': 30,
    'size_max_length': 10,
    'sale_price_min': 0.01,
    'sale_price_max': 9999.99,
    'stock_min': 0,
    'stock_max': 9999,
    'required_fields': ['brand', 'model', 'size', 'color']
}

# Export/Import Configuration
EXPORT_CONFIG = {
    'default_export_format': 'csv',  # csv, xlsx, json
    'include_headers': True,
    'date_format': '%Y-%m-%d %H:%M:%S',
    'decimal_places': 2,
    'export_directory': 'exports'
}

# Shoe Size Configuration
SIZE_CONFIG = {
    'size_system': 'US',  # US, EU, UK, CM
    'allow_half_sizes': True,
    'size_validation': True,
    'size_ranges': {
        'US': {'min': 4.0, 'max': 18.0},
        'EU': {'min': 35, 'max': 52},
        'UK': {'min': 3.0, 'max': 17.0},
        'CM': {'min': 22.0, 'max': 32.0}
    }
}

def get_config(section):
    """Get configuration for a specific section"""
    config_map = {
        'database': DATABASE_CONFIG,
        'barcode': BARCODE_CONFIG,
        'ui': UI_CONFIG,
        'inventory': INVENTORY_CONFIG,
        'sales': SALES_CONFIG,
        'printing': PRINTING_CONFIG,
        'backup': BACKUP_CONFIG,
        'security': SECURITY_CONFIG,
        'logging': LOGGING_CONFIG,
        'features': FEATURE_FLAGS,
        'validation': VALIDATION_RULES,
        'export': EXPORT_CONFIG,
        'sizes': SIZE_CONFIG
    }
    
    return config_map.get(section, {})

def update_config(section, key, value):
    """Update a configuration value"""
    config = get_config(section)
    if config and key in config:
        config[key] = value
        return True
    return False

def reset_config(section=None):
    """Reset configuration to defaults"""
    # This would reload default values
    # Implementation would depend on how you want to handle config persistence
    pass

# Custom shoe types/categories (easily configurable)
SHOE_CATEGORIES = [
    'Athletic',
    'Casual',
    'Formal',
    'Boots',
    'Sandals',
    'Sneakers',
    'Dress Shoes',
    'Work Shoes',
    'Running Shoes',
    'Basketball Shoes',
    'Soccer Cleats',
    'High Heels',
    'Flats',
    'Loafers',
    'Oxfords'
]

# Available shoe brands (easily configurable)
SHOE_BRANDS = [
    'Nike',
    'Adidas',
    'Puma',
    'Reebok',
    'New Balance',
    'Converse',
    'Vans',
    'Under Armour',
    'ASICS',
    'Brooks',
    'Skechers',
    'Timberland',
    'Dr. Martens',
    'Clarks',
    'Cole Haan',
    'Other'
]

# Available colors (easily configurable)
SHOE_COLORS = [
    'Black',
    'White',
    'Brown',
    'Navy',
    'Gray',
    'Red',
    'Blue',
    'Green',
    'Yellow',
    'Pink',
    'Purple',
    'Orange',
    'Beige',
    'Tan',
    'Multi-Color',
    'Other'
]