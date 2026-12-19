from pygame import *
from random import randint, choice
init()
font.init()


'''from PIL import Image, ImageOps

with Image.open('sobachka.png') as original:
    mirrored = ImageOps.mirror(original)
    mirrored.save('sobacka2.png')'''


WIN_WIDTH = 1400
WIN_HEIGHT = 750
FPS = 70
STEP = 3
lost = 0
MUSIKA = ['Equatorial Complex.mp3', 'Newer Wave.mp3']

class GameSprite(sprite.Sprite):

    def __init__(self, filename, x, y, width, height, speed=0):
        super().__init__()
        self.image = transform.scale(image.load(filename), (width, height))
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = speed
        
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        draw.rect(screen, (255, 0, 0), self.rect, 5)

class Rock_it(GameSprite):

    direction_up = False
    direction_down = False

    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.top > 0:
            self.rect.y -= self.speed
            self.direction_up = True
            self.direction_down = False
        elif keys[K_s] and self.rect.bottom < WIN_HEIGHT:
            self.rect.y += self.speed
            self.direction_up = False
            self.direction_down = True
        else:
            self.direction_up = False
            self.direction_down = False

    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.top > 0:
            self.rect.y -= self.speed
            self.direction_up = True
            self.direction_down = False
        elif keys[K_DOWN] and self.rect.bottom < WIN_HEIGHT:
            self.rect.y += self.speed
            self.direction_up = False
            self.direction_down = True
        else:
            self.direction_up = False
            self.direction_down = False

class Ball(GameSprite):

    def __init__(self, filename, width, height, speed):
        super().__init__(filename, WIN_WIDTH // 2, WIN_HEIGHT // 2, width, height)
        self.speed_x = speed
        self.speed_y = speed
        self.random_speed()

    def random_speed(self):
        self.speed_x *= choice((-1, 1))
        self.speed_y *= choice((-1, 1))
    
    def reset(self):
        self.rect.center = (WIN_WIDTH // 2, WIN_HEIGHT// 2)
        self.random_speed()

    def update(self, platform_l, platform_r):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if sprite.collide_rect(self, platform_l):
            self.speed_x = abs(self.speed_x)
            if platform_l.direction_up:
                #print('вверх лечу')
                self.speed_y = -1 * abs(self.speed_y)
            elif platform_l.direction_down:
                #print('вниз лечу')
                self.speed_y = abs(self.speed_y)

        elif sprite.collide_rect(self, platform_r):
            self.speed_x = -1 * abs(self.speed_x)
            if platform_r.direction_up:
                #print('вверх лечу')
                self.speed_y = -1 * abs(self.speed_y)
            elif platform_r.direction_down:
                #print('вниз лечу')
                self.speed_y = abs(self.speed_y)

        if self.rect.y <= 0:
            self.speed_y = abs(self.speed_y)
        elif self.rect.bottom >= WIN_HEIGHT:
            self.speed_y = - abs(self.speed_y)

#print(backround.get_width(), '*', backround.get_height())
def main():
    okoshko = display.set_mode((WIN_WIDTH, WIN_HEIGHT))
    clock = time.Clock()
    icon = transform.scale(image.load('iconca_cat.jpg'), (32, 32))
    display.set_icon(icon)
    display.set_caption("miau game")
    #mouse.set_visible(0)
    backround = transform.scale(image.load('kosmos.jpg'), (WIN_WIDTH, WIN_HEIGHT))

    '''print(backround.get_width())
    print(backround.get_height())'''

    okoshko.blit(backround, (0, 0))
    display.update()

    mixer.init()  #подключение музыки
    mixer.music.load(choice(MUSIKA))
    mixer.music.set_volume(0.2) #звууук
    mixer.music.play(loops=-1)
    #money = mixer.Sound('money.ogg')
    #kick = mixer.Sound('kick.ogg')

    SCHET_L = 0
    SCHET_R = 0

    main_font = font.SysFont('Verdana', 60)
    schet = main_font.render(f'{SCHET_L} : {SCHET_R}', True, (128, 148, 175))
    schet_rect = schet.get_rect(midtop=(WIN_WIDTH // 2, 5))

    guy1 = Rock_it('cat.png', 60, WIN_HEIGHT // 2, 100, 150, 6)
    guy2 = Rock_it('sobacka2.png',WIN_WIDTH - 60, WIN_HEIGHT // 2, 100, 150, 6)
    pizza = Ball('pizza.png', 70, 70, 4)

    game = True
    while True:
        for e in event.get():
            if e.type == QUIT:
                return
                #elif e.key == game not game:
            elif e.type == MOUSEBUTTONDOWN:
                print(e.pos)
            elif not game and e.type == KEYDOWN and e.key == K_SPACE:
                ...
                mixer.music.load(choice(MUSIKA))
                mixer.music.play(loops=-1)
                game = True

        if game:
            guy1.update_l()
            guy2.update_r()
            pizza.update(guy1, guy2)

            okoshko.blit(backround, (0, 0))
            guy1.draw(okoshko)
            guy2.draw(okoshko)
            pizza.draw(okoshko)
            okoshko.blit(schet, schet_rect)

            if pizza.rect.right < 0:
                SCHET_R += 1
                schet = main_font.render(f'{SCHET_L} : {SCHET_R}', True, (128, 148, 175))
                schet_rect = schet.get_rect(midtop=(WIN_WIDTH // 2, 5))
                pizza.reset()
            elif pizza.rect.left > WIN_WIDTH:
                SCHET_L += 1
                schet = main_font.render(f'{SCHET_L} : {SCHET_R}', True, (128, 148, 175))
                schet_rect = schet.get_rect(midtop=(WIN_WIDTH // 2, 5))
                pizza.reset()



            if False:
                game = False
                font1 = font.SysFont('Verdana', 70)
                nadpis = font1.render(
                    'GAME OVER', False, (201, 1, 55)
                )
                nadpis_rect = nadpis.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGHT // 2))
                font68 = font.SysFont('Verdana', 40)
                restart_nadpis = font68.render(
                    'нажмите SPACE чтобы начать сначала', False, (201, 201, 201)
                )
                nadpis_rect68 = restart_nadpis.get_rect(midtop=(WIN_WIDTH // 2, nadpis_rect.bottom + 100))
                okoshko.blit(nadpis, nadpis_rect)
                okoshko.blit(restart_nadpis, nadpis_rect68)
                mixer.music.fadeout(3000)



        display.update()     
        clock.tick(FPS)

if __name__ == "__main__":
    main()
    quit()