from pygame import*
from random import randint
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = background = transform.scale(image.load(player_image),(size_x,size_y))
        self.player_speed = player_speed

        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    
    def reset(self):
        window.blit(self.image, (self.rect.x , self.rect.y))


class Player(GameSprite):

    def update_r(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.player_speed

        if keys[K_s] and self.rect.y < win_height:
            self.rect.y += self.player_speed

    def update_l(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.player_speed

        if keys[K_DOWN] and self.rect.y < win_height:
            self.rect.y += self.player_speed

back_color = (200,255,255)

win_height = 500
win_wight = 600

window = display.set_mode((win_wight,win_height))
window.fill(back_color)

game = True
finish = False
clock = time.Clock()
fps = 60

rocket1 = Player("rocket1.png",30,200,50,150,4)
rocket2 = Player("rocket1.png",520,200,50,150,4)
ball = GameSprite("ball.png",200,200,50,50,4)

speed_x = randint(-3,3)
speed_y = randint(-3,3)

while game:
    for e in event.get():
        if e.type == QUIT:
            game = false

    if not finish:
        window.fill(back_color)
        rocket2.update_l()
        rocket1.update_r()

        ball.rect.x += speed_x
        ball.rect.y += speed_y

        rocket1.reset()
        rocket2.reset()

        ball.reset()

    display.update()
    clock.tick(fps)