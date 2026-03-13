from pygame import K_BACKSPACE, K_ESCAPE, K_RETURN
from pygame.font import SysFont
from constants import NUM_KEY_CHARS

#class that deals with getting numerical inputs and checking them
class NumInput:
    def __init__(self, correct_input: str):
        if not correct_input.isnumeric():
            quit("correct_input must be numeric")
        
        self.correct_input = correct_input
        self.length = len(correct_input)

        self.input = ""
    
    def append(self, n: str):
        self.input += n
    
    def check(self):
        correct = self.input == self.correct_input

        self.input = ""

        return correct

class NumInputDisplay:
    def __init__(self, app):
        self.app = app

        self.font = SysFont("", 36)

        #reference to the clickable sprite that opens the input display
        self.input_reciever = None

        self.surf = None

        self.pos = (0, 0)

        self.text_pos = (0, 0)
        self.char_spacing = 0

        self.active = False

        self.num_input = NumInput("0000")
    
    def update(self):
        if self.active:
            self.app.level_window.blit(self.surf, self.pos)

            for key in NUM_KEY_CHARS:
                #type numbers
                if self.app.key_state_just_pressed[key]:
                    self.num_input.append(NUM_KEY_CHARS[key])
                    self.update_surf()
                
            if self.app.key_state_just_pressed[K_BACKSPACE]:
                #backspace
                self.num_input.input = self.num_input.input[:-1]
                self.update_surf()
            
            if self.app.key_state_just_pressed[K_RETURN]:
                #check the input
                if self.num_input.check():
                    self.active = False
                    self.app.complete_objective(self.input_reciever.objective)
                
                self.update_surf()
            
            if self.app.key_state_just_pressed[K_ESCAPE]:
                #exit
                self.active = False

                self.num_input.input = ""
    
    def update_surf(self):
        self.surf = self.input_reciever.num_input_style["image"].copy()
        text_pos = self.input_reciever.num_input_style["text_pos"]
        char_spacing = self.input_reciever.num_input_style["char_spacing"]

        for i, digit in enumerate(self.num_input.input):
            self.surf.blit(self.font.render(digit, True, (0, 0, 0)), (text_pos[0] + char_spacing * i, text_pos[1]))
    
    def show(self, input_reciever):
        #set self.input_reciever to reference the clickable that was just clicked on
        self.input_reciever = input_reciever
        self.num_input.correct_input = input_reciever.correct_input
        self.surf = input_reciever.num_input_style["image"].copy()
        self.pos = ((self.app.level_window.size[0] - self.surf.size[0]) / 2, (self.app.level_window.size[1] - self.surf.size[1]) / 2)

        self.active = True