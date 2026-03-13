from pygame.sprite import Group
from pygame.mouse import get_just_pressed, get_pos

class ClickableGroup(Group):
    def __init__(self, app):
        super().__init__()
        self.app = app
    
    def update(self):
        lmb_just_pressed = get_just_pressed()[0]
        absolute_mouse_pos = get_pos()
        mouse_pos = (absolute_mouse_pos[0] - self.app.level_window_offset[0], absolute_mouse_pos[1] - self.app.level_window_offset[1])

        for c_sprite in self:
            c_sprite.update(lmb_just_pressed, mouse_pos, self.app)