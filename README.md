# Mouse Jiggler

This is a Python script that simulates mouse movement to prevent the system from entering sleep mode or messaging apps from changing your status to "Away".

The program runs in the background without any visible window.

## Features

- **Smooth Movement**: The mouse doesn't teleport but glides smoothly to a new position, simulating human-like movement.
- **Activity Detection**: The script automatically pauses if it detects the user is moving the mouse.
- **Automatic Reactivation**: If the user stops moving the mouse, the script reactivates after 15 seconds of inactivity.
- **Easy Exit**: To close the program, simply hold down the **`Esc`** key for 2 seconds.

## How to Use

Simply run the `mouse_jiggler.exe` file generated after compiling. The program will start running in the background.

## Building from Source

If you want to build the script yourself, you will need Python and PyInstaller.

1. Install dependencies: `pip install pynput`
2. Run PyInstaller: `python -m PyInstaller --onefile --noconsole mouse_jiggler.py`

The executable will be located in the `dist` folder.
