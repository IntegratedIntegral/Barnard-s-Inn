from pygame import Surface, K_ESCAPE
from pygame.font import SysFont
from text_wrap import text_wrap

class NoteDisplay:
    def __init__(self, app):
        self.app = app
        self.font = SysFont("comic sans", 24)

        self.surf: Surface = None
        
        self.pos = (0.0, 0.0)

        self.active = False
    
    def update(self):
        if self.active:
            self.app.level_window.blit(self.surf, self.pos)

            if self.app.key_state_just_pressed[K_ESCAPE]: self.active = False
    
    def show(self, style: Surface, text: str):
        self.surf = style["image"].copy()

        text_width = self.surf.size[0] - 2 * style["horizontal_padding"]
        text_pos = (style["horizontal_padding"], style["top_padding"])

        self.surf.blit(self.font.render(
            text_wrap(text, self.font, text_width),
            True, (0, 0, 0)
        ), text_pos)

        self.pos = ((self.app.level_window.size[0] - self.surf.size[0]) / 2, (self.app.level_window.size[1] - self.surf.size[1]) / 2)

        self.active = True