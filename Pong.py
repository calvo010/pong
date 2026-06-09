from pygame import *

init()

# Ventana
ANCHO = 700
ALTO = 500

goal = 11

player1_score = 0
player2_score = 0

font.init()
font1 = font.SysFont('Square Sans Serif', 36)
font2 = font.SysFont('Square Sans Serif', 36)


window = display.set_mode((ANCHO, ALTO))
display.set_caption("Pong")

background = transform.scale(
    image.load("Black_colour.jpg.webp"),
    (ANCHO, ALTO)
)

# ================= CLASES =================

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_speed, player_x, player_y, width, height):
        super().__init__()

        self.image = transform.scale(image.load(player_image),(width, height))

        self.speed = player_speed
        self.rect = self.image.get_rect()

        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class RaquetaIzquierda(GameSprite):
    def update(self):
        keys = key.get_pressed()

        if keys[K_w] and self.rect.top > 0:
            self.rect.y -= self.speed

        if keys[K_s] and self.rect.bottom < ALTO:
            self.rect.y += self.speed


class RaquetaDerecha(GameSprite):
    def update(self):
        keys = key.get_pressed()

        if keys[K_UP] and self.rect.top > 0:
            self.rect.y -= self.speed

        if keys[K_DOWN] and self.rect.bottom < ALTO:
            self.rect.y += self.speed


class Ball(GameSprite):
    def __init__(self, player_image, player_speed, player_x, player_y, width, height):
        super().__init__(player_image,player_speed,player_x,player_y,width,height)

        self.speed_x = player_speed
        self.speed_y = player_speed

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        # Rebote arriba y abajo
        if self.rect.top <= 0:
            self.speed_y *= -1

        if self.rect.bottom >= ALTO:
            self.speed_y *= -1

    def collide(self, player1, player2):

        if self.rect.colliderect(player1.rect):
            self.rect.left = player1.rect.right
            self.speed_x *= -1

        if self.rect.colliderect(player2.rect):
            self.rect.right = player2.rect.left
            self.speed_x *= -1

    def reset_ball(self):
        self.rect.center = (ANCHO // 2, ALTO // 2)

        self.speed_x *= -1
        self.speed_y *= -1


# ================= OBJETOS =================

raqueta1 = RaquetaIzquierda("Pala_Pong.png",7,30,200,20,100)

raqueta2 = RaquetaDerecha("Pala_Pong.png",7,650,200,20,100)

pelota = Ball("Pelota_Pong.png",5,ANCHO // 2 - 10,ALTO // 2 - 10,20,20)

# ================= BUCLE PRINCIPAL =================

clock = time.Clock()
FPS = 60
finish = False
game = True
font1 = font.SysFont('Arial', 40)
win1 = font1.render('Ha ganado player 1', True, (255, 215, 0))
win2 = font1.render('Ha ganado player 2', True, (255, 215, 0))
while game:

    for e in event.get():
        if e.type == QUIT:
            game = False
    if not finish:
        # Actualizar
        raqueta1.update()
        raqueta2.update()

        pelota.update()
        pelota.collide(raqueta1, raqueta2)

        # Puntuación
        if pelota.rect.left <= 0:
            player2_score += 1
            pelota.reset_ball()

        if pelota.rect.right >= ANCHO:
            player1_score += 1
            pelota.reset_ball()

        # Dibujar
        window.blit(background, (0, 0))

        text_player1 = font2.render(" " + str(player1_score),True,(255, 255, 255))

        text_player2 = font2.render(" " + str(player2_score),True,(255, 255, 255))

        window.blit(text_player1, (300, 20))
        window.blit(text_player2, (400, 20))

        raqueta1.reset()
        raqueta2.reset()
        pelota.reset()



        if player1_score >= goal:
                finish = True
                window.blit(win1, (100, 200))
                finish = True
        if player2_score >= goal:
                finish = True
                window.blit(win2, (100, 200))
                finish = True

        display.update()
    clock.tick(FPS)


    
quit()