import pygame

from player import Player
#creer une classe pour le jeu
class Game:
  
    def __init__(self):
        #generer je joueur
        self.player = Player()
        self.pressed ={}