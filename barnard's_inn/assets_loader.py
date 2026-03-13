from os.path import join
from pygame.image import load

def load_alpha(*path: list[str]):
    return load(join("assets", *path)).convert_alpha()

def load_solid(*path: list[str]):
    return load(join("assets", *path)).convert()

def load_clickable_images():
    clickable_images = {
        "note0": load_alpha("objects", "note0.png"),
        "ad": load_alpha("objects", "ad.png"),
        "door": load_solid("objects", "door.png"),
        "stairs": load_solid("objects", "stairs.png"),
        "monitor": load_alpha("objects", "monitor.png"),
        "login": load_alpha("objects", "login.png"),
        "exit": load_alpha("objects", "exit.png"),
        "box": load_alpha("objects", "box.png"),
        "crack": load_alpha("objects", "crack.png"),
        "computer": load_alpha("objects", "computer.png"),
        "executable": load_alpha("objects", "executable.png"),
        "num_pad": load_alpha("objects", "num_pad.png"),
        "password_button": load_alpha("objects", "password_button.png")
    }

    return clickable_images

def load_note_display_styles():
    #a style is a dict that describes an image, text position and spacing
    note_display_styles = {
        "note": {
            "image": load_alpha("displays", "note.png"),
            "horizontal_padding": 15,
            "top_padding": 85
        },
        "ad": {
            "image": load_alpha("displays", "ad.png"),
            "horizontal_padding": 15,
            "top_padding": 210
        }
    }

    return note_display_styles

def load_num_input_styles():
    num_input_styles = {
        "num_pad": {
            "image": load_alpha("displays", "num_pad.png"),
            "text_pos": (17, 16),
            "char_spacing": 20
        },
        "password": {
            "image": load_solid("displays", "password.png"),
            "text_pos": (12, 8),
            "char_spacing": 16
        }
    }
    
    return num_input_styles

def load_backgrounds():
    backgrounds = {
        "admin_room": load_solid("backgrounds", "admin_room.png"),
        "storage": load_solid("backgrounds", "storage.png"),
        "basement": load_solid("backgrounds", "basement.png"),
        "computer": load_solid("backgrounds", "computer.png")
    }

    return backgrounds