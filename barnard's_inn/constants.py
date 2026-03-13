from pygame import K_0, K_1, K_2, K_3, K_4, K_5, K_6, K_7, K_8, K_9, K_KP0, K_KP1, K_KP2, K_KP3, K_KP4, K_KP5, K_KP6, K_KP7, K_KP8, K_KP9

WINDOW_SIZE = (1600, 900)
MIN_LEVEL_WINDOW_POS_X = 250
LEVEL_WINDOW_POS_Y = 10

OVERLAY_COLOUR = (99, 169, 207)
OVERLAY_ALPHA_START = 16
OVERLAY_ALPHA_END = 96

MESSAGE_COLOUR = (126, 205, 247)

#measured in sec
TIMER_MAX = 780.0 #13 minutes

NUM_KEY_CHARS = {
    K_0: "0",
    K_KP0: "0",
    K_1: "1",
    K_KP1: "1",
    K_2: "2",
    K_KP2: "2",
    K_3: "3",
    K_KP3: "3",
    K_4: "4",
    K_KP4: "4",
    K_5: "5",
    K_KP5: "5",
    K_6: "6",
    K_KP6: "6",
    K_7: "7",
    K_KP7: "7",
    K_8: "8",
    K_KP8: "8",
    K_9: "9",
    K_KP9: "9"
}

#states
S_START = 0
S_GAME = 1
S_END = 2