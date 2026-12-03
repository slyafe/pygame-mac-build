import pygame
import os
import sys
def resource_path(relative_path):
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


pygame.init()
pygame.mixer.init()
pygame.mixer.music.load(resource_path("song.mp3"))
pygame.mixer.music.set_volume(0.2)
Width, Hieght = 800, 600
screen = pygame.display.set_mode((Width, Hieght))
pygame.display.set_caption("Gta6")
player = pygame.Rect(400-10, 300-10, 20, 20)
win = pygame.Rect(0, 0, 50, 50)
kill = [pygame.Rect(400-50, 0, 100, 300),
        ]



killpos = (400, 300)
winpos = (700, 300)
startpos = (100, 300)
accel = 2 
deaccel = 0.5 
clock = pygame.time.Clock()
speedx = 0
speedy = 0
player.center = startpos


win.center = winpos
print("\n" * 100)
stage = 1
timer = 0
end = False
timerstarted = False
fpstimer = 5
pygame.mixer.music.play(loops=-1)
running = True
while running:
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                        running = False
                        end = False
                elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_m:
                                if pygame.mixer.music.get_volume() > 0:
                                        pygame.mixer.music.set_volume(0)
                                else:
                                        pygame.mixer.music.set_volume(0.2)
        
        if end == False:
                if timerstarted == True:
                        timer += (1/60) * dt
                timescale = clock.tick(60)
                dt = timescale / 16.667
                fpstimer += (1/60) *dt
                keys = pygame.key.get_pressed()
                if keys[pygame.K_w]:
                        speedy -= (accel * dt)
                        timerstarted = True
                if keys[pygame.K_s]:
                        speedy += (accel * dt)
                        timerstarted = True
                if keys[pygame.K_a]:
                        speedx -= (accel * dt)
                        timerstarted = True
                if keys[pygame.K_d]:
                        speedx += (accel * dt)
                        timerstarted = True
                
                        

                speedy = max(-15, min(speedy, 15))
                speedx = max(-15, min(speedx, 15))



                if player.collidelist(kill) != -1:
                        player.center = startpos
                        speedy = 0
                        speedx = 0
                if player.colliderect(win):
                        stage += 1
                        player.center = startpos
                        speedy = 0
                        speedx = 0
                        if stage == 2:
                                kill = None
                                kill = [pygame.Rect(200-50, 0, 100, 250), (200+200, 600-400, 100, 400)]
                                
                        if stage == 3:
                                kill = [pygame.Rect(200-25, 0, 100, 200), pygame.Rect(400-25, 300-150, 100, 300), pygame.Rect(600-25, 600-200, 100, 200)]
                        if  stage == 4:
                                end = True
                                print(f"You beat the game in {timer:.2f}")
                                print(f"Join the discord at https://discord.gg/RTDPEEJaEE to submit your time")
                

                if speedy < 0:
                        speedy += (deaccel * dt)
                        if speedy > 0:
                                speedy = 0
                if speedy > 0:
                        speedy -= (deaccel * dt)
                        if speedy < 0:
                                speedy = 0
                if speedx < 0:
                        speedx += (deaccel * dt)
                        if speedx > 0:
                                speedx = 0
                if speedx > 0:
                        speedx -= (deaccel * dt)
                        if speedx < 0:
                                speedx = 0

                if keys[pygame.K_r]:
                        end = False
                        timer = 0
                        player.center = startpos
                        stage = 1
                        speedx = 0
                        speedy = 0
                        kill = [pygame.Rect(400-50, 0, 100, 300)]
                        timerstarted = False

                player.y += (speedy * dt)
                player.x += (speedx * dt)


                player.clamp_ip(screen.get_rect())
                
                screen.fill((30,30,30))


                
                for wall in kill:
                        pygame.draw.rect(screen, (255, 0, 0), wall)
                pygame.draw.rect(screen, (0, 200, 100), player)
                pygame.draw.rect(screen, (0, 100, 200), win)

                font = pygame.font.SysFont("arial", 36)
                timer_text = font.render(f"{timer:.2f}", False, (255, 255, 255))

                
                text_pos = (400, 50)
                
                
                text_rect = timer_text.get_rect(center=text_pos)
                if fpstimer > 1: 
                        fps = clock.get_fps()
                        fpstimer = 0
                fpstext = font.render(f"{fps:.0f}FPS", True, (255, 255, 255))

                screen.blit(fpstext, (0, 0))
                screen.blit(timer_text, text_rect)


        
        
                pygame.display.flip()
        if end == True:
                keys = pygame.key.get_pressed()
                if keys[pygame.K_ESCAPE]:
                        running = False
                if keys[pygame.K_r]:
                        end = False
                        timer = 0
                        player.center = startpos
                        stage = 1
                        speedx = 0
                        speedy = 0
                        kill = [pygame.Rect(400-50, 0, 100, 300)]
                        timerstarted = False
                        


