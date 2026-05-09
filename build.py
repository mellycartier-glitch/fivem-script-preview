import PyInstaller.__main__
import sys
import os

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Build the .exe
PyInstaller.__main__.run([
    'main.py',
    '--onefile',  # Create single .exe file
    '--windowed',  # No console window
    '--icon=assets/icon.ico',  # App icon (optional)
    '--name=FiveM-Script-Preview',  # Executable name
    '--distpath=' + os.path.join(script_dir, 'dist'),
    '--buildpath=' + os.path.join(script_dir, 'build'),
    '--specpath=' + os.path.join(script_dir, 'build'),
])

print("\n✅ Build complete! Find your .exe in the 'dist' folder")
