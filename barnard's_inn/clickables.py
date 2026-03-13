from pygame import Rect
from pygame.sprite import Sprite

#generic sprite class for sprites that do stuff when clicked on, aka clickables
class Clickable(Sprite):
    def __init__(self, groups: list, clickable_images: list, data: dict):
        super().__init__(groups)

        self.image = clickable_images[data["image"]]
        #only use size parameter if it is provided, otherwise just use the image's size
        self.rect = Rect(data["pos"], data["size"] if "size" in data else self.image.size)

        self.display_text = data["display_text"]

        self.required_objective = data["required_objective"] if "required_objective" in data else ""

        self.hovered = False
        self.pressed = False
        self.active = False
    
    def update(self, just_clicked: bool, mouse_pos: tuple[int, int], app):
        old_hovered = self.hovered
        self.hovered = self.rect.collidepoint(mouse_pos[0], mouse_pos[1])

        #if mouse moves onto clickable, set the text of the text display
        if not old_hovered and self.hovered: app.text_display.set_text(self.display_text)

        #if mouse moves off clickable, clear the text display
        elif old_hovered and not self.hovered: app.text_display.clear()

        self.pressed = just_clicked and self.hovered

        #if clickable has a required objective then it can only be activated if the objective is complete
        if self.required_objective:
            if app.progress[self.required_objective]:
                self.active = self.pressed
            
            elif self.pressed:
                #if that objective isn't complete but the player still clicks, warn them that the objective needs to be complete first
                app.warn(self.required_objective)
        
        #if there is no required objective, then the clickable can be activated whenever
        else:
            self.active = self.pressed
    
    def draw(self, window):
        window.blit(self.image, self.rect)

#clickables that load new levels when clicked on
class Door(Clickable):
    def __init__(self, groups: list, clickable_images: list, data: dict):
        super().__init__(groups, clickable_images, data)
        self.level_fn = data["level_fn"]
    
    def update(self, just_clicked: bool, mouse_pos: tuple[int, int], app):
        super().update(just_clicked, mouse_pos, app)

        if self.active:
            app.text_display.clear()
            app.note_display.active = False
            app.num_input_display.active = False
            app.level.load_level(self.level_fn)

#clickables that shows an image with text on screen
class Note(Clickable):
    def __init__(self, groups: list, clickable_images: list, note_display_styles, data: dict):
        super().__init__(groups, clickable_images, data)
        self.note_display_style = note_display_styles[data["note_display_style"]]
        self.text = data["text"]
    
    def update(self, just_clicked: bool, mouse_pos: tuple[int, int], app):
        super().update(just_clicked, mouse_pos, app)

        if self.active: app.note_display.show(self.note_display_style, self.text)

#clickables that complete an objective when clicked on
class Objective(Clickable):
    def __init__(self, groups: list, clickable_images: list, data: dict):
        super().__init__(groups, clickable_images, data)
        #key for the Main.progress dictionary
        self.objective = data["objective"]
        self.delete_when_complete = data["delete_when_complete"] if "delete_when_complete" in data else False
    
    def update(self, just_clicked: bool, mouse_pos: tuple[int, int], app):
        super().update(just_clicked, mouse_pos, app)

        if self.active:
            app.complete_objective(self.objective)

            if self.delete_when_complete: self.kill()

#clickables that show a numerical input display when clicked on
class InputReciever(Clickable):
    def __init__(self, groups: list, clickable_images: list, num_input_styles, data: dict):
        super().__init__(groups, clickable_images, data)
        self.correct_input = data["correct_input"]
        self.num_input_style = num_input_styles[data["num_input_style"]]
        self.objective = data["objective"]
    
    def update(self, just_clicked: bool, mouse_pos: tuple[int, int], app):
        super().update(just_clicked, mouse_pos, app)

        if self.active:
            app.num_input_display.show(self) #TODO