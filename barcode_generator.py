from barcode import Code128
from barcode.writer import ImageWriter
import os
from datetime import datetime

class BarcodeGenerator:
    def __init__(self, output_dir="barcodes"):
        self.output_dir = output_dir
        self.ensure_output_dir()
    
    def ensure_output_dir(self):
        """Create output directory if it doesn't exist"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def generate_barcode(self, shoe_id, custom_text=None):
        """
        Generate a barcode for the given shoe ID
        
        Args:
            shoe_id (int): The unique shoe ID
            custom_text (str, optional): Custom text to display below barcode
        
        Returns:
            str: Path to the generated barcode image
        """
        try:
            # Create barcode object
            barcode_data = str(shoe_id).zfill(6)  # Pad with zeros to make it 6 digits
            code128 = Code128(barcode_data, writer=ImageWriter())
            
            # Generate filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"shoe_{shoe_id}_{timestamp}"
            filepath = os.path.join(self.output_dir, filename)
            
            # Configure barcode options
            options = {
                'module_width': 0.2,
                'module_height': 15.0,
                'quiet_zone': 6.5,
                'font_size': 10,
                'text_distance': 5.0,
                'background': 'white',
                'foreground': 'black',
            }
            
            # Add custom text if provided
            if custom_text:
                options['text'] = f"{barcode_data} - {custom_text}"
            
            # Save barcode
            full_path = code128.save(filepath, options=options)
            
            return full_path
            
        except Exception as e:
            raise Exception(f"Failed to generate barcode: {str(e)}")
    
    def generate_batch_barcodes(self, shoe_data_list):
        """
        Generate barcodes for multiple shoes
        
        Args:
            shoe_data_list (list): List of dictionaries containing shoe data
        
        Returns:
            list: List of generated barcode file paths
        """
        generated_files = []
        
        for shoe_data in shoe_data_list:
            try:
                shoe_id = shoe_data['id']
                custom_text = f"{shoe_data.get('brand', '')} {shoe_data.get('model', '')} - Size {shoe_data.get('size', '')}"
                
                filepath = self.generate_barcode(shoe_id, custom_text)
                generated_files.append(filepath)
                
            except Exception as e:
                print(f"Failed to generate barcode for shoe ID {shoe_data.get('id', 'unknown')}: {str(e)}")
        
        return generated_files
    
    def create_printable_sheet(self, barcode_paths, sheet_filename=None):
        """
        Create a printable sheet with multiple barcodes
        This is a basic implementation - you might want to use PIL or reportlab for better layouts
        
        Args:
            barcode_paths (list): List of barcode image file paths
            sheet_filename (str, optional): Name for the output sheet file
        
        Returns:
            str: Path to the printable sheet
        """
        try:
            from PIL import Image, ImageDraw, ImageFont
            
            # Create a new image for the sheet (A4 size at 300 DPI)
            sheet_width = 2480  # A4 width at 300 DPI
            sheet_height = 3508  # A4 height at 300 DPI
            sheet = Image.new('RGB', (sheet_width, sheet_height), 'white')
            
            # Load barcodes and arrange them
            barcodes_per_row = 3
            barcode_width = 600
            barcode_height = 200
            margin = 50
            
            x_offset = margin
            y_offset = margin
            
            for i, barcode_path in enumerate(barcode_paths):
                if os.path.exists(barcode_path):
                    # Load and resize barcode
                    barcode_img = Image.open(barcode_path)
                    barcode_img = barcode_img.resize((barcode_width, barcode_height), Image.Resampling.LANCZOS)
                    
                    # Calculate position
                    row = i // barcodes_per_row
                    col = i % barcodes_per_row
                    
                    x = x_offset + col * (barcode_width + margin)
                    y = y_offset + row * (barcode_height + margin)
                    
                    # Check if we're still within sheet bounds
                    if y + barcode_height < sheet_height:
                        sheet.paste(barcode_img, (x, y))
            
            # Save the sheet
            if sheet_filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                sheet_filename = f"barcode_sheet_{timestamp}.png"
            
            sheet_path = os.path.join(self.output_dir, sheet_filename)
            sheet.save(sheet_path, 'PNG', dpi=(300, 300))
            
            return sheet_path
            
        except ImportError:
            # Fallback if PIL is not available
            print("PIL (Pillow) is not installed. Cannot create printable sheet.")
            return None
        except Exception as e:
            raise Exception(f"Failed to create printable sheet: {str(e)}")
    
    def validate_barcode(self, barcode_data):
        """
        Validate if barcode data is in correct format
        
        Args:
            barcode_data (str): Barcode data to validate
        
        Returns:
            bool: True if valid, False otherwise
        """
        try:
            # Check if it's a valid number
            int(barcode_data)
            return True
        except ValueError:
            return False
    
    def get_barcode_info(self, barcode_path):
        """
        Extract information from barcode filename
        
        Args:
            barcode_path (str): Path to barcode file
        
        Returns:
            dict: Information extracted from filename
        """
        filename = os.path.basename(barcode_path)
        parts = filename.replace('.png', '').split('_')
        
        info = {}
        if len(parts) >= 3:
            info['type'] = parts[0]  # 'shoe'
            info['id'] = parts[1]    # shoe ID
            info['timestamp'] = '_'.join(parts[2:])  # creation timestamp
        
        return info
    
    def cleanup_old_barcodes(self, days_old=30):
        """
        Remove barcode files older than specified days
        
        Args:
            days_old (int): Remove files older than this many days
        
        Returns:
            int: Number of files removed
        """
        if not os.path.exists(self.output_dir):
            return 0
        
        import time
        current_time = time.time()
        cutoff_time = current_time - (days_old * 24 * 60 * 60)
        
        removed_count = 0
        for filename in os.listdir(self.output_dir):
            file_path = os.path.join(self.output_dir, filename)
            if os.path.isfile(file_path):
                file_time = os.path.getmtime(file_path)
                if file_time < cutoff_time:
                    try:
                        os.remove(file_path)
                        removed_count += 1
                    except OSError:
                        pass  # Skip files that can't be removed
        
        return removed_count