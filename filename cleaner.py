# Import required modules
import os  # For file operations
import re  # For pattern matching with regular expressions

# Get the folder where this script is located
folder_path = os.path.dirname(os.path.abspath(__file__))

# Loop through all items in the folder
for filename in os.listdir(folder_path):
    # Check if it's a file (not a subfolder)
    if os.path.isfile(os.path.join(folder_path, filename)):
        
        # Remove _OceanofPDF.com_ prefix using regex pattern
        # ^ means start of string, \. escapes the dot
        new_name = re.sub(r'^_OceanofPDF\.com_', '', filename, flags=re.IGNORECASE)
        
        # Split filename into name and extension
        name, ext = os.path.splitext(new_name)
        # Replace underscores with spaces in the name part only
        new_name = name.replace('_', ' ') + ext
        
        # Only rename if the filename actually changed
        if new_name != filename:
            # Create full paths for old and new filenames
            old_path = os.path.join(folder_path, filename)
            new_path = os.path.join(folder_path, new_name)
            # Actually rename the file
            os.rename(old_path, new_path)
            # Show what was renamed
            print(f"Renamed: {filename} -> {new_name}")
