import time
from pycaw.pycaw import AudioUtilities
import screen_brightness_control as sbc

# -------- Audio Init (NEW SAFE WAY) --------
devices = AudioUtilities.GetSpeakers()
volume = devices.EndpointVolume   # ✅ بدل Activate تمامًا

# -------- Delay Control --------
last_time = 0
DELAY = 0.3

# -------- Volume Functions --------
def volume_20():
    volume.SetMasterVolumeLevelScalar(0.2, None)

def volume_50():
    volume.SetMasterVolumeLevelScalar(0.5, None)

def volume_100():
    volume.SetMasterVolumeLevelScalar(1.0, None)

def volume_up():
    current = volume.GetMasterVolumeLevelScalar()
    volume.SetMasterVolumeLevelScalar(min(current + 0.05, 1.0), None)

def volume_down():
    current = volume.GetMasterVolumeLevelScalar()
    volume.SetMasterVolumeLevelScalar(max(current - 0.05, 0.0), None)

def mute_unmute():
    volume.SetMute(not volume.GetMute(), None)

# -------- Brightness Functions  --------
def brightness_up():
    current = sbc.get_brightness()[0]
    sbc.set_brightness(min(current + 10, 100))

def brightness_down():
    current = sbc.get_brightness()[0]
    sbc.set_brightness(max(current - 10, 0))

# -------- Main Action Router --------
def run_action(gesture_name):
    global last_time

    if gesture_name is None:
        return

    if time.time() - last_time < DELAY:
        return

    actions = {
        "OPEN HAND": volume_up,
        "FIST": volume_down,
        "LIKE": mute_unmute,
        "PEACE": volume_20,
        "FOUR" :  volume_50,
        "POINTING": volume_100,
        "THREE_High": brightness_up,   
        "THREE_Low": brightness_down  
    }

    if gesture_name in actions:
        actions[gesture_name]()
        last_time = time.time()
