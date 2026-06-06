from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, p_image, p_x, p_y, p_speed):
        super().__init__
        self.image = transform.scale(image.load(p_image), (65, 65))
        self.speed = p_speed
        self.rect = self.image.get_rect()
        self.rect.x = p_x
        self.rect.y = p_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[K_RIGHT] and self.rect.x < ww - 80:
            self.rect.x += self.speed
        if keys_pressed[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_DOWN] and self.rect.y < wh - 80:
            self.rect.y += self.speed

class Enemy(GameSprite):
    direction = 'left'
    def update(self):
        if self.rect.x <= 470:
            self.direction = 'right'
        if self.rect.x >= ww - 85:
            self.direction = 'left'

        if self.direction == 'left':
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wx, wy, ww, wh):
        super().__init__()
        self.color_1 = color_1
        self.color_2 = color_2
        self.color_3 = color_3
        self.width = ww
        self.height = wh

        self.image = Surface([self.width, self.height])
        self.image.fill((color_1, color_2, color_3))

        self.rect = self.image.get_rect()
        self.rect.x = wx
        self.rect.y = wy

    def draw_wall(self):
        draw.rect(window, (self.color_1, self.color_2, self.color_3), (self.rect.x, self.rect.y, self.width, self.height))
ww = 700
wh = 500

window = display.set_mode((ww, wh))
display.set_caption('Maze')

background = transform.scale(image.load('background.jpg'), (ww, wh))

w1 = Wall(102, 51, 0, 100, 20, 450, 10)
w2 = Wall(102, 51, 0, 100, 480, 350, 10)
w3 = Wall(102, 51, 0, 100, 20, 10, 380)
w4 = Wall(102, 51, 0, 200, 130, 10, 350)
w5 = Wall(102, 51, 0, 450, 130, 10, 360)
w6 = Wall(102, 51, 0, 300, 20, 10, 350)
w7 = Wall(102, 51, 0, 390, 120, 130, 10)

hero = Player('hero.png', 5, wh-80, 4)
cyborg = Enemy('cyborg.png', ww-80, 280, 4)
treasure = GameSprite('treasure.png', ww-120, wh-80, 4)
game = True
finish = False
clock = time.Clock()
FPS = 60

font.init()
font = font.Font(None, 70)
win = font.render('YOU WIN', True, (255, 215, 0))
lose = font.render('YOU LOSE', True, (180, 0, 0))

mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play()

money = mixer.Sound('money.ogg')
kick = mixer.Sound('kick.ogg')

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
       window.blit(background, (0, 0))
       hero.update()
       cyborg.update()
       
       hero.reset()
       cyborg.reset()
       treasure.reset()

       w1.draw_wall()
       w2.draw_wall()
       w3.draw_wall()
       w4.draw_wall()
       w5.draw_wall()
       w6.draw_wall()
       w7.draw_wall()

       if sprite.collide_rect(hero, cyborg) or sprite.collide_rect(hero, w1) or sprite.collide_rect(hero, w2) or sprite.collide_rect(hero, w2) or sprite.collide_rect(hero, w3) or sprite.collide_rect(hero, w4) or sprite.collide_rect(hero, w5) or sprite.collide_rect(hero, w6) or sprite.collide_rect(hero, w7):
           finish = True
           window.blit(lose, (200, 200))
           kick.play()
       if sprite.collide_rect(hero, treasure):
           finish = True
           window.blit(win, (200, 200))
           money.play()

    display.update()
    clock.tick(FPS)