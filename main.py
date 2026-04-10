import pygame, sys, math
from settings import * 
from player import Player
from rock_slime import RockSlime
from rock_golem import RockGolem

def check_defeat(enemies):
    for enemy in enemies:
        if enemy.rect.top > SCREEN_HEIGHT:
            return False

    if kill_count == TARGET_KILL:
        return False
    
    return True

def sprite_collision(enemies, arrows):
    global hit_sound, kill_count
    for enemy in enemies:
        for arrow in arrows:
            if enemy.rect.colliderect(arrow.rect):
                enemy.health -= 1
                arrow.kill()
                hit_sound.play()                         
                
                if enemy.health <= 0:
                    enemy.kill()
                    kill_count += 1
    
pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Tower Defense')
clock = pygame.time.Clock()

game_active = False
bg_music = pygame.mixer.Sound(BG_MUSIC)

ground_img = pygame.image.load(GROUND_IMG).convert_alpha()
ground_img = pygame.transform.rotozoom(ground_img, 0, 0.4)
ground_rect = ground_img.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))

player = Player(SCREEN_WIDTH // 2, 370)
player_group = pygame.sprite.GroupSingle(player)
arrow_group = pygame.sprite.Group()

enemy_group = pygame.sprite.Group()

# sound
hit_sound = pygame.mixer.Sound(HIT_SOUND)
hit_sound.set_volume(0.5)

e_rock_slime_timer = pygame.USEREVENT + 1
pygame.time.set_timer(e_rock_slime_timer, 3000)

e_rock_golem_timer = pygame.USEREVENT + 2
pygame.time.set_timer(e_rock_golem_timer, 10000)

bow_stand = pygame.image.load(BOW_IMG).convert_alpha()
bow_stand = pygame.transform.rotozoom(bow_stand, 0, 0.9)
bow_rect = bow_stand.get_rect(center=(250, SCREEN_HEIGHT // 2))
arrow_stand = pygame.image.load(ARROW_IMG).convert_alpha()
arrow_stand = pygame.transform.rotozoom(arrow_stand, 90, 1)
arrow_rect = bow_stand.get_rect(center=(360, 210))

# Text
sm_font = pygame.font.Font(None, 23)
title_font = pygame.font.Font(None, 45)
font = pygame.font.Font(None, 40)
title_text = title_font.render('Tower Defense', False, '#F5C857')
title_rect = title_text.get_rect(center = (SCREEN_WIDTH // 2, 40))
message_text = font.render('Press SPACE to start', False, '#FFEE91')
message_rect = message_text.get_rect(center = (SCREEN_WIDTH // 2, 350))

win_text = font.render('You have defeated all the enemies', False, '#FFEE91')
win_rect = win_text.get_rect(center = (SCREEN_WIDTH // 2, 350))

objective_bg = pygame.Surface((180, 25), pygame.SRCALPHA)
objective_bg.fill((0,0,0, 128))
objective_bg_rect = objective_bg.get_rect(topleft=(0, 0))

kill_count = 0

while True:
    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()
            
        if not game_active:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                bg_music.play(loops = -1)
                game_active = True
                kill_count = 0                
            
        if game_active:
            if event.type == e_rock_slime_timer:
                enemy_group.add(RockSlime())
            if event.type == e_rock_golem_timer:
                enemy_group.add(RockGolem())                    
            
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pos = pygame.mouse.get_pos()
                player.shoot(mouse_pos, current_time, arrow_group)
        
    if game_active:        
        screen.blit(ground_img, ground_rect)    

        mouse = pygame.mouse.get_pos()
        player_x, player_y = player.rect.center

        dx = mouse[0] - player_x
        dy = mouse[1] - player_y
        angle = math.degrees(math.atan2(dy, dx))   
        
        player_group.update(mouse, angle)
        arrow_group.update()
        enemy_group.update()

        sprite_collision(enemy_group, arrow_group)
        game_active = check_defeat(enemy_group)

        player_group.draw(screen)
        arrow_group.draw(screen)
        enemy_group.draw(screen)
    
        screen.blit(objective_bg, objective_bg_rect)
   
        remaining_enemies = sm_font.render(f"Remaining Enemies: {TARGET_KILL - kill_count}", True, 'white')
        kill_rect = remaining_enemies.get_rect(topleft=(5,5))
        screen.blit(remaining_enemies, kill_rect)
    
    else:
        bg_music.stop()
        screen.fill('#E2852E')        
        screen.blit(title_text, title_rect)
        screen.blit(bow_stand, bow_rect)
        screen.blit(arrow_stand, arrow_rect)

        arrow_group.empty()
        enemy_group.empty()
        
        if kill_count <= 0:
            screen.blit(message_text, message_rect)

        elif kill_count >= TARGET_KILL:
            screen.blit(win_text, win_rect)
        else:
            score_text = font.render(f"Enemies killed: {kill_count}", False, '#FFEE91')
            score_rect = score_text.get_rect(center = (SCREEN_WIDTH // 2, 350))
            screen.blit(score_text, score_rect)

    pygame.display.flip()
    clock.tick(60)