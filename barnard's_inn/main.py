from json import load
import pygame as pg
from assets_loader import load_clickable_images, load_note_display_styles, load_num_input_styles, load_backgrounds
from constants import *
from level import Level
from note_display import NoteDisplay
from numerical_input import NumInputDisplay
from text_display import TextDisplay, TimerDisplay, MessageDisplay

class Main:
    def __init__(self):
        pg.init()
        
        self.window = pg.display.set_mode(WINDOW_SIZE)
        self.level_window = pg.Surface((0, 0))
        self.level_window_offset = (0, 0)

        self.running = True

        self.clickable_images = load_clickable_images()
        self.note_display_styles = load_note_display_styles()
        self.num_input_styles = load_num_input_styles()
        self.backgrounds = load_backgrounds()

        self.start_text_display = TextDisplay(self, (WINDOW_SIZE[0] / 2, 200), 30, anchor_point="topmiddle")
        self.start_text_display.set_text("""
            It is winter, and a massive earthquake has struck town, leaving most buildings in complete ruin.
            You and your fellow survivors seek refuge at Barnard's Inn, which was recently put out of business
            and is one of the few buildings that still stand.
            However night is approaching; it will get very cold.
            You have only a few minutes to reactivate the building's heating system before everyone freezes
            to death.
            
            Left click: interact with objects
            Esc: Stop interacting with notes/numerical inputs
            1-9: type numbers
            
            press Enter to start
        """)
        self.note_display = NoteDisplay(self)
        self.num_input_display = NumInputDisplay(self)
        self.text_display = TextDisplay(self, (WINDOW_SIZE[0] / 2, 812), 32, anchor_point="topmiddle")
        self.timer_display = TimerDisplay(self, (10, 100), 20, "Time remaining:\n", TIMER_MAX)
        self.progress_display = TextDisplay(self, (10, 200), 20, text_colour=(250, 240, 42))
        self.message_display = MessageDisplay(self, (1300, 812), 30, 2.5, anchor_point="topmiddle")
        self.end_text_display = TextDisplay(self, (WINDOW_SIZE[0] / 2, 200), 30, anchor_point="topmiddle")

        self.overlay_alpha = OVERLAY_ALPHA_START
        self.use_overlay = True

        with open("campaign.json") as file:
            campaign = load(file)
            self.level = Level(self, campaign["start_level_fn"])
            self.progress = {objective["name"]: False for objective in campaign["objectives"]}
            self.objective_messages = {objective["name"]: objective["message"] for objective in campaign["objectives"]}
            self.warning_messages = {objective["name"]: objective["warning"] for objective in campaign["objectives"]}
            self.win_objective = campaign["win_objective"]
            del campaign

        self.state = S_START

        self.key_state_just_pressed = None

        self.delta_t = 0.0
        self.clock = pg.time.Clock()

        while self.running:
            self.update()

            mouse_pos = pg.mouse.get_pos()
            pg.display.set_caption(f"{(mouse_pos[0] - self.level_window_offset[0], mouse_pos[1] - self.level_window_offset[1])}")
        
        pg.quit()
    
    def update(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.running = False
            
        self.window.fill((0, 0, 0))

        self.key_state_just_pressed = pg.key.get_just_pressed()

        if self.state == S_GAME:
            self.update_game()
        elif self.state == S_START:
            self.update_start()
        elif self.state == S_END:
            self.end_text_display.update()
        
        pg.display.flip()

        self.delta_t = self.clock.tick(60) / 1000
    
    def update_game(self):
        self.check_failure()

        self.level.update()
        self.note_display.update()
        self.num_input_display.update()

        #overlay with a blue colour
        self.overlay_alpha = pg.math.lerp(OVERLAY_ALPHA_START, OVERLAY_ALPHA_END, 1 - self.timer_display.time / TIMER_MAX)
        self.overlay_surf.set_alpha(self.overlay_alpha)
        if self.use_overlay: self.level_window.blit(self.overlay_surf)
        self.window.blit(self.level_window, self.level_window_offset)

        self.text_display.update()
        self.timer_display.update()
        self.progress_display.update()
        self.message_display.update()

    def update_start(self):
        #update the start scene
        self.start_text_display.update()

        #switch to the game scene when return is pressed
        if self.key_state_just_pressed[pg.K_RETURN]: self.state = S_GAME

    def check_failure(self):
        if self.timer_display.time_is_up:
            self.end_text_display.set_text("""
                The sun has set, and hypothermia has taken the lives of you and your fellow survivors.
            """)

            self.state = S_END
    
    def check_win(self):
        if self.progress[self.win_objective]:
            self.end_text_display.set_text(f"""
                You have reactivated the inn's heating system, saving your life and those of your companions. You
                now sleep comfortably through the cold night.
                
                You took {round(TIMER_MAX - self.timer_display.time)} seconds.
            """)

            self.state = S_END
    
    def complete_objective(self, objective: str):
        self.progress[objective] = True

        #show message
        self.message_display.show(self.objective_messages[objective])

        #set text of the progress display
        text = "Progress:"
        for o in self.progress:
            if self.progress[o]: text += "\n" + self.objective_messages[o]

        self.progress_display.set_text(text)

        self.check_win()
    
    def warn(self, objective: str):
        self.message_display.show(self.warning_messages[objective])
    
    def set_level_window_size(self, size):
        self.level_window = pg.Surface(size)
        self.level_window_offset = (
            max((WINDOW_SIZE[0] - size[0]) / 2, MIN_LEVEL_WINDOW_POS_X),
            LEVEL_WINDOW_POS_Y
        )

        self.set_overlay()
    
    def set_overlay(self):
        self.overlay_surf = pg.Surface(self.level_window.size)
        self.overlay_surf.fill(OVERLAY_COLOUR)
        self.overlay_surf.set_alpha(self.overlay_alpha)
    

if __name__ == "__main__":
    Main()