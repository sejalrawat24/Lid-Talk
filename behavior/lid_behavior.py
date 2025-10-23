# behavior/lid_behavior.py
import pygame
from pathlib import Path

class LidBehavior:
    def __init__(self):
        pygame.mixer.init()
        assets = Path(__file__).parent.parent / "assets"  # ensures correct path
        self.sounds = {
            "yawn": assets / "yawn.wav",
            "whistle": assets / "whistle.wav"
        }
        print("[LidBehavior] Sounds loaded")

    def play(self, sound_key):
        try:
            pygame.mixer.music.load(str(self.sounds[sound_key]))
            pygame.mixer.music.play()
            print(f"[LidBehavior] Playing {sound_key}")
        except Exception as e:
            print(f"[Error] Unable to play sound: {e}")

    def react_to_angle(self, angle):
        if angle > 100:
            self.play("yawn")
        else:
            self.play("whistle")
