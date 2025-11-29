import pygame
import os


class MusicPlay:
    def __init__(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        music_path = os.path.join(current_dir, 'Rust_music.mp3')
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.load(music_path)
        pygame.mixer.music.play(-1)
