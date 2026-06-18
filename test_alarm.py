import pygame
import time

pygame.mixer.init()
pygame.mixer.music.load("alarm.wav")
pygame.mixer.music.play()

time.sleep(5)
