import pygame
import random

#class des monstres
class Monster(pygame.sprite.Sprite):
    def __init__(self,game):
        super().__init__()
        self.game = game
        self.health=100
        self.max_health=100
        self.attack =0.1
        self.image= pygame.image.load('assets/image/mummy.png')
        self.rect=self.image.get_rect()
        self.rect.x= 1000 + random.randint(0,300)
        self.rect.y=540
        self.velovity= random.randint(1,3)

    def damage(self,amount):
        #infiger les degats
        self.health -=amount

        #verifier si son nouveau nombre de pv est 0
        if self.health <= 0:
            #Reapparaitre comme un nouveau monstre
            self.rect.x= 1000 + random.randint(0,300)
            self.velovity= random.randint(1,3)
            self.health =self.max_health

    def update_health_bar(self,surface):
        #dessiner la jauge de vie
        pygame.draw.rect(surface,(60,63,60),[self.rect.x +20,self.rect.y -20,self.max_health,5])
        pygame.draw.rect(surface,(111,210,46),[self.rect.x +20,self.rect.y -20,self.health,5])

    def forward(self):
        #le deplacement ne se fait que si il n't a pas de collision acec un joueur
        if not self.game.check_collision(self,self.game.all_players):
            self.rect.x-=self.velovity
        #si le monstre est en colision avec le joueur
        else:
            self.game.player.damage(self.attack)


    
