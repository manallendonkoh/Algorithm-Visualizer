import pygame

def initialise():
    pygame.init()
    pygame.font.init()
    width=1270
    height=740
    screen=pygame.display.set_mode((width,height))
    running=True
    clock=pygame.time.Clock()

    while running:
        screen.fill("white")
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False

        keys=pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            running=False

        #coords (temporary)
        pos=pygame.mouse.get_pos()
        t_s=coords(pos)
        screen.blit(t_s,(100,700))



        pygame.display.update()
        clock.tick(60)
    pygame.quit()

initialise()

def coords(position):
    pygame.font.init()
    my_font=pygame.font.SysFont("arial",10) 
    text_surface=my_font.render(f"x: {position[0]}, y: {position[1]}",True,(255,255,255))
    return text_surface