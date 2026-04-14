#subir librerias
import os
import pygame
import random
import button






pygame.init()
#tiempo/fps
tiempo = pygame.time.Clock()
fps = 60
#ventana de juego/ tamaño
panel_abajo= 150
screen_width= 800
screen_height = 400 + panel_abajo

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Super Juego Super PYTHON")

#definir variables de juego
current_fighter = 1
total_fighters = 3
action_cooldown = 0 
action_wait_time  = 90
attack = False
potion = False
potion_effect = 15
clicked = False
game_over = 0

#definir fuentes
font = pygame.font.SysFont("Comic Sans", 26)

#definir color
rojo = (255, 0, 0)
verde = (0, 255, 0)



#pantalla
#ruta absoluta del archivo
base_path = os.path.dirname(__file__)

#ubicacion imagenes
bg_path = os.path.join(base_path, "img", "Background", "background.png")
panel_path = os.path.join(base_path, "img", "Icons", "panel.png")
victory_path = os.path.join(base_path, "img", "Icons", "victory.png")
defeat_path = os.path.join(base_path, "img", "Icons", "defeat.png")
sword_path = os.path.join(base_path, "img", "Icons", "sword.png")
button_path = os.path.join(base_path, "img", "Icons", "potion.png")
repeat_path = os.path.join(base_path, "img", "Icons", "restart.png")


#subir imagen  backgrond
background_img = pygame.image.load(bg_path).convert_alpha()

#subir imagen panel
panel_img = pygame.image.load (panel_path).convert_alpha()
#imagen boton
potion_img = pygame.image.load (button_path).convert_alpha()
#subir imagen victoria/derrota
victory_img = pygame.image.load (victory_path).convert_alpha()
defeat_img = pygame.image.load(defeat_path).convert_alpha()
#restart
restart_img = pygame.image.load(repeat_path).convert_alpha()
#subir imagen de espada
sword_img = pygame.image.load (sword_path).convert_alpha()


#funcion para hacer texto imagen
def draw_text(text, font, text_col, x, y):
    img = font.render(text, True, text_col)
    screen.blit(img, (x, y))
     
#mostrar imagen codigo
def draw_bg():
     screen.blit(background_img, (0, 0))
def draw_panel():
     #dibujar rectangulo del panel
     screen.blit(panel_img, (0, screen_height - panel_abajo))
     #mostrar stats knight
     draw_text(f"{knight.name} HP: {knight.hp}", font, rojo, 100, screen_height - panel_abajo + 10)
     for count, i in enumerate(bandit_list):
         #mostrar nombre y hp
         draw_text(f"{i.name} HP: {i.hp}", font, rojo, 550, (screen_height - panel_abajo + 10) + count * 60)

         

#clase peleador
#crear peleador y caracteristicas q aplican a peleadores
class fighter():
    def __init__(self, x, y, name, max_hp, strength, potions):
        #darle vida a las propiedades/subir imagen del peleador/crear rectangulo invisible que da el tamaño y movilidad al peleador/subir ubicacion de la imagen del peleador y aumentar tamaño
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.strength = strength
        self.start_potions = potions
        self.potions = potions
        self.alive = True
        self.animation_list = []
        self.frame_index = 0
        #action 0=nada/1= ataque/ 2 =daño/ 3=muerte
        self.action = 0
        self.update_time = pygame.time.get_ticks()
        #animaciones estatica
        temp_list = []
        for i in range (8):
             img_path = os.path.join(base_path, "img", self.name, "Idle", f"{i}.png")
             img = pygame.image.load(img_path).convert_alpha()
             img = pygame.transform.scale(img, (img.get_width() * 3, img.get_height() * 3))
             temp_list.append(img)
        self.animation_list.append(temp_list)

        #animaciones ataque
        temp_list = []
        for i in range (8):
             img_path = os.path.join(base_path, "img", self.name, "Attack", f"{i}.png")
             img = pygame.image.load(img_path).convert_alpha()
             img = pygame.transform.scale(img, (img.get_width() * 3, img.get_height() * 3))
             temp_list.append(img)
        self.animation_list.append(temp_list)
        
        #animaciones daño
        temp_list = []
        for i in range (3):
             img_path = os.path.join(base_path, "img", self.name, "Hurt", f"{i}.png")
             img = pygame.image.load(img_path).convert_alpha()
             img = pygame.transform.scale(img, (img.get_width() * 3, img.get_height() * 3))
             temp_list.append(img)
        self.animation_list.append(temp_list)

        #animaciones muerte
        temp_list = []
        for i in range (10):
             img_path = os.path.join(base_path, "img", self.name, "Death", f"{i}.png")
             img = pygame.image.load(img_path).convert_alpha()
             img = pygame.transform.scale(img, (img.get_width() * 3, img.get_height() * 3))
             temp_list.append(img)
        self.animation_list.append(temp_list)

        self.image= self.animation_list [self.action][self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.center =(x, y)


    def update(self):
        animation_cooldown = 100 
        #manejar animacion
        #actualizar imagen
        self.image= self.animation_list [self.action][self.frame_index]
        #ver si paso suficiente tiempo desde la ultima actualizacion para pasar a siguiente frame
        if pygame.time.get_ticks() - self.update_time > animation_cooldown:
            self.update_time = pygame.time.get_ticks()
            self.frame_index +=1 
        #loop de animacion/pasar de imagen 0 hasta la 8 y de vuelta
        if self.frame_index >= len(self.animation_list[self.action]):
            if self.action == 3:
                self.frame_index = len(self.animation_list[self.action]) - 1
            else:
                self.idle()

    def idle(self):
        #setear variables a animacion de idle
        self.action = 0
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()


    def attack(self, target):
        #dañar enemigo
        rand = random.randint(-5, +5)
        damage = self.strength + rand
        target.hp -= damage
        #correr animacion de daño
        target.hurt()
        #chequear vida
        if target.hp < 1:
            target.hp = 0
            target.alive = False
            target.death()
        damage_text =  DamageText(target.rect.centerx, target.rect.y,  str(damage), rojo)
        damage_text_group.add(damage_text)
        #setear variables a animacion de ataque
        self.action = 1
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
    def draw(self):
        screen.blit(self.image, self.rect)

    def hurt(self):
        #setear variables a animacion de daño
        self.action = 2
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()

    def death(self):
        #setear variables a animacion de muerte
        self.action = 3
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()

    def reset (self):
        self.alive = True
        self.potions = self.start_potions
        self.hp = self.max_hp
        self.frame_index = 0
        self.action = 0
        self.update_time = pygame.time.get_ticks()


class HealthBar ():
    def __init__ (self, x, y, hp, max_hp):
        self.x= x
        self.y = y 
        self.hp = hp
        self.max_hp = max_hp
    def draw(self, hp):
        #actualizar con nueva vida
        self.hp = hp
        #calcular ratio de vida
        ratio= self.hp / self.max_hp
        pygame.draw.rect(screen, rojo, (self.x, self.y, 150, 20))
        pygame.draw.rect(screen, verde, (self.x, self.y, 150 * ratio, 20))


class DamageText(pygame.sprite.Sprite):
    def __init__ (self, x, y, damage, colour):
        pygame.sprite.Sprite.__init__(self)
        self.image = font.render(damage, True, colour)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.counter = 0

    def update(self):
        #subir texto del daño
        self.rect.y -= 1
    #borrar texto despues de segundos
        self.counter += 1
        if self.counter > 30:
            self.kill()

damage_text_group = pygame.sprite.Group()
#personaje = clase(ubicacion_j, ubicacion_img, stats)
knight =  fighter(200, 260, "Knight", 30 ,10, 3)
bandit1 = fighter(550, 270, "Bandit", 20, 6, 1)
bandit2 = fighter(700, 270, "Bandit", 20, 6, 1)

bandit_list =[]
bandit_list.append(bandit1)
bandit_list.append(bandit2)

knight_health_bar = HealthBar(100, screen_height - panel_abajo + 40, knight.hp, knight.max_hp)
bandit1_health_bar = HealthBar(550, screen_height - panel_abajo + 40, bandit1.hp, bandit1.max_hp)
bandit2_health_bar = HealthBar(550, screen_height - panel_abajo + 100, bandit2.hp, bandit2.max_hp)
#crear botones
potion_button = button.Button(screen, 100, screen_height - panel_abajo + 70, potion_img, 64, 64 )
restart_button = button.Button(screen, 330, 120, restart_img, 120, 30 )


     
#Loop del juego
run = True
while run:
    #decirle al juego que corra a 60 fps
    tiempo.tick(fps)


    ##mostrar imagen correr
    draw_bg()
    draw_panel()
    knight_health_bar.draw(knight.hp)
    bandit1_health_bar.draw(bandit1.hp)
    bandit2_health_bar.draw(bandit2.hp)
    knight.update()
    knight.draw()
    for bandit in bandit_list:
        bandit.update()
        bandit.draw()

    #dibujar dmg txt
    damage_text_group.update()
    damage_text_group.draw(screen)


    #control acciones de jugador
    #resetear variables de accion
    attack = False
    potion = False
    target = None
    #volver visible al mouse
    pygame.mouse.set_visible(True)

    pos = pygame.mouse.get_pos()
    for count, bandit in enumerate(bandit_list):
        if bandit.rect.collidepoint(pos):
            #esconder mouse
            pygame.mouse.set_visible(False)
            #mostrar espada en lugar de mouse
            screen.blit (sword_img, pos)
            #decirle que targetee al enemigo el cual fue clickeado 
            if clicked == True and bandit.alive == True:
                attack = True
                target = bandit_list[count]

    
    if potion_button.draw():
        potion = True
    #mostrar cantidad de pociones
    draw_text(str(knight.potions), font, rojo, 150, screen_height - panel_abajo + 70)





    if game_over == 0 :

        #action de jugador
        if knight.alive == True:
            if current_fighter == 1:
                action_cooldown += 1
                if action_cooldown >= action_wait_time:
                    #loop de action del jugador
                    #ataque
                    if attack == True and target != None:

                        knight.attack(target)
                        current_fighter += 1
                        action_cooldown = 0
                    #pocion
                    if potion == True:
                        if knight.potions > 0:
                            #check si la pocion cura al jugador mas alla de full hp
                            if knight.max_hp - knight.hp > potion_effect:
                                heal_amount = potion_effect
                            else:
                                heal_amount = knight.max_hp - knight.hp
                            knight.hp += heal_amount
                            knight.potions -= 1
                            damage_text =  DamageText(knight.rect.centerx, knight.rect.y,  str(heal_amount), verde)
                            damage_text_group.add(damage_text)
                            action_cooldown = 0

        else:
            game_over= -1   

        #accion enemiga
        for count, bandit in enumerate(bandit_list):
            if current_fighter == 2 + count:
                if bandit.alive == True:
                    action_cooldown += 1
                    if action_cooldown >= action_wait_time:
                        #check vida antes de atacar
                        if (bandit.hp / bandit.max_hp) < 0.5 and bandit.potions > 0:
                            #check si la pocion cura al enemigo  mas alla de full hp
                            if bandit.max_hp - bandit.hp > potion_effect:
                                heal_amount = potion_effect
                            else:
                                heal_amount = bandit.max_hp - bandit.hp
                            bandit.hp += heal_amount
                            bandit.potions -= 1
                            damage_text =  DamageText(bandit.rect.centerx, bandit.rect.y,  str(heal_amount), verde)
                            damage_text_group.add(damage_text)
                            action_cooldown = 0

                        #ataque
                        else: 

                            bandit.attack(knight)
                            current_fighter += 1
                            action_cooldown = 0
                else:
                    current_fighter += 1


        #resetear turnos
        if current_fighter> total_fighters:
            current_fighter = 1

    #check si los bandit murieron
    alive_bandits = 0
    for bandit in bandit_list:
        if bandit.alive ==True:
            alive_bandits += 1
    if alive_bandits == 0:
        game_over = 1

    #check game over
    if game_over != 0:
        if game_over == 1:
            screen.blit(victory_img,(250, 50))
        if game_over == -1:
            screen.blit(defeat_img,(290, 50))
        if restart_button.draw():
            knight.reset()
            for bandit in bandit_list:
                bandit.reset()
            current_fighter = 1
            action_cooldown
            game_over = 0
   #cerrar la pantalla
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run= False
        if event.type == pygame.MOUSEBUTTONDOWN:
            clicked = True
        else:
            clicked = False    



    pygame.display.update()


pygame.quit()