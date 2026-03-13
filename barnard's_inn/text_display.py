from pygame import Surface
from pygame.font import SysFont
from constants import MESSAGE_COLOUR

class TextDisplay:
    def __init__(self, app, pos: tuple[float, float], text_size: int, anchor_point: str="topleft", text_colour: tuple[int, int, int]=(255, 255, 255)):
        self.app = app

        self.font = SysFont("arial", text_size)

        self.text_surf: Surface = None

        self.anchor_point = anchor_point
        if anchor_point == "topleft":
            self.left = pos[0]
        elif anchor_point == "topmiddle":
            self.middle_x = pos[0]
            self.left: float = None
        
        self.text_colour = text_colour
        
        self.top = pos[1]
    
    def update(self):
        if self.text_surf: self.app.window.blit(self.text_surf, (self.left, self.top))
    
    def set_text(self, text: str):
        self.text_surf = self.font.render(text, True, self.text_colour, bgcolor=(0, 0, 0))
        if self.anchor_point == "topmiddle":
            self.left = self.middle_x - self.text_surf.size[0] / 2
    
    def clear(self):
        self.text_surf = None

class TimerDisplay(TextDisplay):
    def __init__(self, app, top_middle: tuple[float, float], text_size: int, text: str, time: float):
        super().__init__(app, top_middle, text_size)

        self.text = text
        
        self.time = time
        self.time_is_up = False

        self.set_text(text + str(int(time)))
    
    def update(self):
        super().update()

        if self.time > 0:
            old_time = self.time
            self.time = max(self.time - self.app.delta_t, 0.0)

            if int(old_time) != int(self.time): self.set_text(self.text + str(int(self.time)))
        else:
            self.time_is_up = True

#a special kind of text display that shows messages only for a certain duration. used to give feedback to player for certain actions
class MessageDisplay(TextDisplay):
    def __init__(self, app, top_middle: tuple[float, float], text_size: int, message_duration: float, anchor_point: str="topleft"):
        super().__init__(app, top_middle, text_size, anchor_point=anchor_point, text_colour=MESSAGE_COLOUR)

        self.message_duration = message_duration

        self.time = 0.0
    
    def update(self):
        if self.time > 0:
            super().update()

            self.time = max(self.time - self.app.delta_t, 0.0)
    
    def show(self, text):
        self.set_text(text)

        self.time = self.message_duration