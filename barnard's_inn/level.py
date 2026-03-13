from json import load
from os.path import join
import pygame as pg
from clickables import Clickable, Door, Note, Objective, InputReciever
from clickable_group import ClickableGroup

class Level():
    def __init__(self, app, level_fn: str):
        self.all_sprites = pg.sprite.Group()
        self.clickable_sprites = ClickableGroup(app)

        self.background_image: pg.Surface = None

        self.app = app

        self.load_level(level_fn)
    
    def update(self):
        self.app.level_window.blit(self.background_image)
        self.clickable_sprites.update()

        self.all_sprites.draw(self.app.level_window)
    
    def load_level(self, level_fn: str):
        #retrieve level data from the level file indicated by level_fn
        with open(join("levels", level_fn)) as file:
            level_data = load(file)
        
        #delete all sprites
        self.all_sprites.empty()
        self.clickable_sprites.empty()

        groups = [self.all_sprites, self.clickable_sprites]

        #spawn new sprites from the new level
        for clickable_data in level_data["clickables"]:
            match clickable_data["type"]:
                case "none":
                    Clickable(
                        groups,
                        self.app.clickable_images,
                        clickable_data
                    )
                case "door":
                    Door(
                        groups,
                        self.app.clickable_images,
                        clickable_data
                    )
                case "note":
                    Note(
                        groups,
                        self.app.clickable_images,
                        self.app.note_display_styles,
                        clickable_data
                    )
                case "objective":
                    if "delete_when_complete" in clickable_data:
                        spawn_sprite = not (clickable_data["delete_when_complete"] and self.app.progress[clickable_data["objective"]])
                    else: spawn_sprite = True

                    if spawn_sprite:
                        Objective(
                            groups,
                            self.app.clickable_images,
                            clickable_data
                        )
                case "input_reciever":
                    InputReciever(
                        groups,
                        self.app.clickable_images,
                        self.app.num_input_styles,
                        clickable_data
                    )

        
        self.app.set_level_window_size(level_data["size"])
        self.app.use_overlay = level_data["use_overlay"]
        
        #set new background image
        self.background_image = self.app.backgrounds[level_data["background"]]