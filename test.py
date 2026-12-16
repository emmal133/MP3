import pygame
pygame.mixer.init(frequency=16000)
pygame.mixer.music.load("settings.mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy() == True:
        continue
