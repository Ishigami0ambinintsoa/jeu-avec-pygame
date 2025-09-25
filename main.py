import pygame
pygame.init()

from game import Game
#generer la fenetre du jeu
pygame.display.set_caption("jeu python")
screen =pygame.display.set_mode((1080,720))

#le backgroud du jeu
background = pygame.image.load('assets/image/bg.jpg')
 
#charger le jeu
game = Game()

running = True

#boucle du jeu
while running:
    #appliquer le background
    screen.blit(background,(0,-200))

    #appliquer l'image du joueur
    screen.blit(game.player.image,(game.player.rect))

    #actualiser les pv du joueur
    game.player.update_health_bar(screen)
 
    #recuperer les projectiles du joueur
    for projectile in game.player.all_projectiles:
        projectile.move()

    #recuperer les monstres de notre jeu
    for monster in game.all_monsters:
        monster.forward()
        monster.update_health_bar(screen)

    #appliquer l'ensemble des image de mon groupe de projectiles
    game.player.all_projectiles.draw(screen)

    #appliquer l'ensemble des images de mon groupe de monstre
    game.all_monsters.draw(screen)

    #verifier si le joueur souhaite aller a gauche ou a droite
    if game.pressed.get(pygame.K_RIGHT) and game.player.rect.x +game.player.rect.width <screen.get_width():
        game.player.move_right()
    elif game.pressed.get(pygame.K_LEFT) and game.player.rect.x>0:
        game.player.move_left()
    
    #mettre a jour l'ecran
    pygame.display.flip()

    #si le joueur ferme la fenetre
    for event in pygame.event.get():
        #si  l'evenement est "fermeture de la fenetre"
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            print("fermeture du jeu")

        #si le joueur lache une touche du clavierG
        elif event.type == pygame.KEYDOWN:
            game.pressed[event.key]=True

            #detecter si latouche espace est enclenchée pour lancer notre projectile
            if event.key == pygame.K_SPACE:
                game.player.launch_projectile()

        elif event.type == pygame.KEYUP:
            game.pressed[event.key]=False

            
