def run_action(gesture_name):
    """نفّذ Action على حسب الجيستشر."""
    if gesture_name is None:
        return

    actions = {
        "thumbs_up": lambda: print("👍 Like!"),
        "peace": lambda: print("✌️ Peace!"),
        "fist": lambda: print("✊ Fist detected"),
    }

    if gesture_name in actions:
        actions[gesture_name]()