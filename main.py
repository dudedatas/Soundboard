
import pygame

# initialize
pygame.init()
pygame.mixer.init()

# window
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Soundboard")

# load sound
key_to_file = {

    pygame.K_a: ("stay_fly.wav"),
    pygame.K_b: ("tell_me_why.wav"),
    pygame.K_y: ("lil_jon_yeah.wav"),
    pygame.K_d: ("lil_jon_what.wav"),
    pygame.K_z: ("lil_jon_ok1.wav"),
    pygame.K_x: ("lil_jon_ok2.wav"),
    pygame.K_c: ("lil_jon_ok3.wav"),
    pygame.K_m: ("mk_finish.wav"),
    pygame.K_u: ("uhh.wav"),
    pygame.K_w: ("what_the_hell.wav"),
    pygame.K_o: ("price_is_right.wav")

}

key_to_sound = {
    key: pygame.mixer.Sound(file)
    for key, file in key_to_file.items()
}

# loop
running = True
while running:
    for event in pygame.event.get():

        #closes display if 'x' is clicked
        if event.type == pygame.QUIT:
            running = False
        
        #condition when key is pressed
        if event.type == pygame.KEYDOWN:

            if event.key in key_to_sound:
                #stops current playing sound and plays new button press
                #ensures that only one sound is playing at a time
                pygame.mixer.stop()

                #plays the sound
                key_to_sound[event.key].play()

            #immediately stops current playing sound 
            elif event.key == pygame.K_q:
                pygame.mixer.stop()

            #closes display window on keypress
            elif event.key == pygame.K_p:
                pygame.quit()


pygame.quit() 