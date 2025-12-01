import time
import random
import traceback
import math
import ctypes
import sys
from pynput import mouse, keyboard

MIN_MOVE_INTERVAL = 1
MAX_MOVE_INTERVAL = 10

MIN_MOVE_DISTANCE = 200
MAX_MOVE_DISTANCE = 600

MIN_PAUSE_INTERVAL = 9999
MAX_PAUSE_INTERVAL = 9999

MIN_PAUSE_DURATION = 10
MAX_PAUSE_DURATION = 15

MOVE_DURATION = 1
MOVE_STEPS = 50

INACTIVITY_REACTIVATION_TIME = 15

mouse_listener = None
keyboard_listener = None
last_human_move_time = time.time()
paused_by_user = False
script_movement = False
esc_press_time = None
exit_program = False

def move_mouse():
    global script_movement
    
    mouse_controller = mouse.Controller()

    script_movement = True
    
    angle = random.uniform(0, 2 * math.pi)
    distance = random.uniform(MIN_MOVE_DISTANCE, MAX_MOVE_DISTANCE)
    
    delta_x = int(distance * math.cos(angle))
    delta_y = int(distance * math.sin(angle))

    step_x = delta_x / MOVE_STEPS
    step_y = delta_y / MOVE_STEPS
    step_delay = MOVE_DURATION / MOVE_STEPS

    for i in range(MOVE_STEPS):
        mouse_controller.move(step_x, step_y)
        time.sleep(step_delay)

def on_move(x, y):
    global last_human_move_time, paused_by_user, script_movement
    
    if script_movement:
        script_movement = False
        return
        
    last_human_move_time = time.time()
    paused_by_user = True

def on_press(key):
    global esc_press_time
    if key == keyboard.Key.esc and esc_press_time is None:
        esc_press_time = time.time()

def on_release(key):
    global esc_press_time
    if key == keyboard.Key.esc:
        esc_press_time = None

def start_listeners():
    global mouse_listener, keyboard_listener
    mouse_listener = mouse.Listener(on_move=on_move)
    mouse_listener.start()
    keyboard_listener = keyboard.Listener(on_press=on_press, on_release=on_release)
    keyboard_listener.start()

def start_jiggler():
    global paused_by_user, last_human_move_time, exit_program, esc_press_time
    
    start_listeners()
    
    next_pause_time = time.time() + random.uniform(
        MIN_PAUSE_INTERVAL * 60, MAX_PAUSE_INTERVAL * 60
    )

    while not exit_program:
        try:
            now = time.time()

            if esc_press_time and now - esc_press_time > 2:
                exit_program = True
                continue

            if paused_by_user:
                if now - last_human_move_time >= INACTIVITY_REACTIVATION_TIME:
                    paused_by_user = False
                else:
                    time.sleep(1)
                    continue

            if now >= next_pause_time:
                pause_duration = random.uniform(MIN_PAUSE_DURATION, MAX_PAUSE_DURATION)
                time.sleep(pause_duration)
                
                next_pause_time = time.time() + random.uniform(
                    MIN_PAUSE_INTERVAL * 60, MAX_PAUSE_INTERVAL * 60
                )
            
            move_mouse()
            
            move_interval = random.uniform(MIN_MOVE_INTERVAL, MAX_MOVE_INTERVAL)
            time.sleep(move_interval)

        except KeyboardInterrupt:
            exit_program = True
        except Exception as e:
            with open("mouse_jiggler_error.log", "a") as f:
                f.write(f"{time.ctime()}: An unexpected error occurred:\n{traceback.format_exc()}\n")
            time.sleep(10)
    
    if mouse_listener:
        mouse_listener.stop()
    if keyboard_listener:
        keyboard_listener.stop()
    sys.exit(0)

if __name__ == "__main__":
    start_jiggler()
