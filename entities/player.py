"""
Clase del jugador (Mario) con animaciones y estados
"""

import pygame
import math
from config import *


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.state = STATE_SMALL
        self.width = 32
        self.height = 32
        self.update_size()

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        # Física
        self.vel_x = 0
        self.vel_y = 0
        self.acceleration = PLAYER_ACCELERATION
        self.speed = PLAYER_SPEED
        self.jump_power = PLAYER_JUMP_POWER
        self.on_ground = False
        self.can_jump = True

        # Estado del jugador
        self.facing_right = True
        self.running = False
        self.jumping = False
        self.crouching = False

        # Animación
        self.animation_frame = 0
        self.animation_timer = 0
        self.animation_speed = 5

        # Estadísticas
        self.score = 0
        self.lives = PLAYER_MAX_LIVES
        self.coins = 0

        # Power-ups
        self.invincible = False
        self.invincible_timer = 0
        self.star_power = False
        self.star_timer = 0
        self.fire_power = False
        self.fireballs = pygame.sprite.Group()

        # Efectos
        self.growing = False
        self.growing_timer = 0
        self.hurt = False
        self.hurt_timer = 0

    def update_size(self):
        """Actualiza el tamaño según el estado"""
        if self.state == STATE_SMALL:
            self.height = 32
        else:
            self.height = 48

        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)

    def update(self, platforms, enemies, items, blocks):
        """Actualizar estado del jugador"""
        keys = pygame.key.get_pressed()

        # Control de movimiento
        self.handle_input(keys)

        # Aplicar física
        self.apply_physics()

        # Movimiento horizontal
        self.rect.x += self.vel_x
        self.check_collision_x(platforms, blocks)

        # Movimiento vertical
        self.rect.y += self.vel_y
        self.on_ground = False
        self.check_collision_y(platforms, blocks)

        # Actualizar animación
        self.update_animation()

        # Actualizar timers
        self.update_timers()

        # Colisiones con items
        self.collect_items(items)

        # Colisiones con enemigos
        game_over = self.check_enemy_collision(enemies)

        # Actualizar fireballs
        self.fireballs.update(platforms)

        # Dibujar
        self.draw()

        # Muerte por caída
        if self.rect.y > SCREEN_HEIGHT + 100:
            game_over = True

        return game_over

    def handle_input(self, keys):
        """Manejar entrada del teclado"""
        # Movimiento horizontal
        if keys[pygame.K_LEFT]:
            self.vel_x -= self.acceleration
            self.facing_right = False
            self.running = True
        elif keys[pygame.K_RIGHT]:
            self.vel_x += self.acceleration
            self.facing_right = True
            self.running = True
        else:
            self.running = False

        # Sprint
        max_speed = PLAYER_SPRINT_SPEED if keys[pygame.K_LSHIFT] else PLAYER_SPEED
        self.vel_x = max(-max_speed, min(max_speed, self.vel_x))

        # Salto
        if keys[pygame.K_SPACE] and self.on_ground and self.can_jump:
            jump_power = (
                PLAYER_BIG_JUMP_POWER
                if self.state != STATE_SMALL
                else PLAYER_JUMP_POWER
            )
            self.vel_y = jump_power
            self.on_ground = False
            self.jumping = True
            self.can_jump = False

        if not keys[pygame.K_SPACE]:
            self.can_jump = True
            if self.jumping and self.vel_y < 0:
                self.vel_y *= 0.5
                self.jumping = False

        # Agacharse (solo si es grande)
        self.crouching = (
            keys[pygame.K_DOWN] and self.on_ground and self.state != STATE_SMALL
        )

        # Disparar fireball
        if keys[pygame.K_LCTRL] and self.fire_power and len(self.fireballs) < 2:
            self.shoot_fireball()

    def apply_physics(self):
        """Aplicar física (gravedad y fricción)"""
        # Gravedad
        if not self.on_ground:
            self.vel_y += GRAVITY
            if self.vel_y > MAX_FALL_SPEED:
                self.vel_y = MAX_FALL_SPEED
        else:
            self.jumping = False

        # Fricción
        if self.on_ground and not self.running:
            self.vel_x *= FRICTION
            if abs(self.vel_x) < 0.1:
                self.vel_x = 0

    def check_collision_x(self, platforms, blocks):
        """Verificar colisiones horizontales"""
        hits = pygame.sprite.spritecollide(self, platforms, False)
        hits += pygame.sprite.spritecollide(self, blocks, False)

        for platform in hits:
            if self.vel_x > 0:  # Moviendo a la derecha
                self.rect.right = platform.rect.left
                self.vel_x = 0
            elif self.vel_x < 0:  # Moviendo a la izquierda
                self.rect.left = platform.rect.right
                self.vel_x = 0

    def check_collision_y(self, platforms, blocks):
        """Verificar colisiones verticales"""
        hits = pygame.sprite.spritecollide(self, platforms, False)
        block_hits = pygame.sprite.spritecollide(self, blocks, False)

        for platform in hits:
            if self.vel_y > 0:  # Cayendo
                self.rect.bottom = platform.rect.top
                self.vel_y = 0
                self.on_ground = True
            elif self.vel_y < 0:  # Saltando hacia arriba
                self.rect.top = platform.rect.bottom
                self.vel_y = 0

        for block in block_hits:
            if self.vel_y > 0:  # Cayendo
                self.rect.bottom = block.rect.top
                self.vel_y = 0
                self.on_ground = True
            elif self.vel_y < 0:  # Golpear bloque desde abajo
                self.rect.top = block.rect.bottom
                self.vel_y = 0
                block.hit()

    def collect_items(self, items):
        """Recolectar items"""
        item_hits = pygame.sprite.spritecollide(self, items, False)

        for item in item_hits:
            if item.type == ITEM_COIN:
                self.coins += 1
                self.score += COIN_VALUE
                item.kill()
            elif item.type == ITEM_MUSHROOM:
                if self.state == STATE_SMALL:
                    self.grow()
                self.score += MUSHROOM_VALUE
                item.kill()
            elif item.type == ITEM_FIRE_FLOWER:
                self.grow()
                self.fire_power = True
                self.score += FLOWER_VALUE
                item.kill()
            elif item.type == ITEM_STAR:
                self.star_power = True
                self.star_timer = 600  # 10 segundos a 60 FPS
                self.score += STAR_VALUE
                item.kill()
            elif item.type == ITEM_1UP:
                self.lives += 1
                item.kill()

    def check_enemy_collision(self, enemies):
        """Verificar colisión con enemigos"""
        if self.invincible or self.hurt:
            return False

        enemy_hits = pygame.sprite.spritecollide(self, enemies, False)

        for enemy in enemy_hits:
            if self.star_power:
                # Con estrella, mata enemigos al tocarlos
                enemy.kill()
                self.score += ENEMY_STOMP_VALUE * 2
            elif self.vel_y > 0 and self.rect.bottom - 10 < enemy.rect.centery:
                # Saltar sobre el enemigo
                enemy.stomp()
                self.vel_y = -10
                self.score += ENEMY_STOMP_VALUE
            else:
                # Recibir daño
                return self.take_damage()

        return False

    def take_damage(self):
        """Recibir daño"""
        if self.state == STATE_SMALL:
            self.lives -= 1
            self.hurt = True
            self.hurt_timer = PLAYER_INVINCIBILITY_TIME
            if self.lives <= 0:
                return True  # Game Over
        else:
            # Reducir tamaño
            self.shrink()

        self.invincible = True
        self.invincible_timer = PLAYER_INVINCIBILITY_TIME
        return False

    def grow(self):
        """Crecer a grande"""
        if self.state == STATE_SMALL:
            self.state = STATE_BIG
            self.growing = True
            self.growing_timer = 30
            old_bottom = self.rect.bottom
            self.update_size()
            self.rect = self.image.get_rect()
            self.rect.bottom = old_bottom

    def shrink(self):
        """Reducir a pequeño"""
        self.state = STATE_SMALL
        self.fire_power = False
        old_bottom = self.rect.bottom
        self.update_size()
        self.rect = self.image.get_rect()
        self.rect.bottom = old_bottom

    def shoot_fireball(self):
        """Disparar bola de fuego"""
        fireball = Fireball(self.rect.centerx, self.rect.centery, self.facing_right)
        self.fireballs.add(fireball)

    def update_timers(self):
        """Actualizar todos los timers"""
        if self.invincible_timer > 0:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.invincible = False

        if self.star_timer > 0:
            self.star_timer -= 1
            if self.star_timer <= 0:
                self.star_power = False

        if self.growing_timer > 0:
            self.growing_timer -= 1
            if self.growing_timer <= 0:
                self.growing = False

        if self.hurt_timer > 0:
            self.hurt_timer -= 1
            if self.hurt_timer <= 0:
                self.hurt = False

    def update_animation(self):
        """Actualizar animación"""
        if self.running and self.on_ground:
            self.animation_timer += 1
            if self.animation_timer >= self.animation_speed:
                self.animation_frame = (self.animation_frame + 1) % 3
                self.animation_timer = 0
        else:
            self.animation_frame = 0

    def draw(self):
        """Dibujar Mario con detalles"""
        self.image.fill((0, 0, 0, 0))  # Transparente

        # Efecto de parpadeo cuando está invencible
        if (self.invincible or self.hurt) and pygame.time.get_ticks() % 200 < 100:
            return

        # Colores según estado
        if self.star_power:
            # Efecto arcoíris con estrella
            color_cycle = pygame.time.get_ticks() % 300
            if color_cycle < 100:
                shirt_color = RED
            elif color_cycle < 200:
                shirt_color = GREEN
            else:
                shirt_color = BLUE
        elif self.fire_power:
            shirt_color = WHITE
            pants_color = RED
        else:
            shirt_color = MARIO_RED
            pants_color = MARIO_BLUE

        offset = 0 if self.state == STATE_SMALL else 8

        # CABEZA
        # Gorra
        cap_rect = pygame.Rect(8, offset, 16, 8)
        pygame.draw.rect(self.image, shirt_color, cap_rect)
        pygame.draw.circle(self.image, shirt_color, (16, offset + 4), 10)

        # Logo M
        pygame.draw.circle(self.image, WHITE, (16, offset + 4), 4)

        # Cara
        face_rect = pygame.Rect(10, offset + 8, 12, 12)
        pygame.draw.ellipse(self.image, MARIO_SKIN, face_rect)

        # Ojos
        eye_y = offset + 12
        pygame.draw.circle(self.image, BLACK, (13, eye_y), 2)
        pygame.draw.circle(self.image, BLACK, (19, eye_y), 2)

        # Nariz
        pygame.draw.circle(self.image, MARIO_SKIN, (16, offset + 14), 2)

        # Bigote
        mustache_points = [(12, offset + 16), (16, offset + 15), (20, offset + 16)]
        pygame.draw.lines(self.image, BLACK, False, mustache_points, 2)

        # CUERPO
        body_y = offset + 20

        # Camisa/Overol
        if self.state == STATE_SMALL:
            # Mario pequeño - solo overol
            body_rect = pygame.Rect(8, body_y, 16, 12)
            pygame.draw.rect(
                self.image, pants_color if self.fire_power else MARIO_BLUE, body_rect
            )

            # Botones
            pygame.draw.circle(self.image, MARIO_YELLOW, (12, body_y + 4), 2)
            pygame.draw.circle(self.image, MARIO_YELLOW, (20, body_y + 4), 2)
        else:
            # Mario grande
            # Camisa
            shirt_rect = pygame.Rect(10, body_y, 12, 8)
            pygame.draw.rect(self.image, shirt_color, shirt_rect)

            # Overol
            overol_points = [
                (8, body_y + 8),
                (24, body_y + 8),
                (22, body_y + 20),
                (10, body_y + 20),
            ]
            pygame.draw.polygon(
                self.image,
                pants_color if self.fire_power else MARIO_BLUE,
                overol_points,
            )

            # Botones
            pygame.draw.circle(self.image, MARIO_YELLOW, (12, body_y + 12), 2)
            pygame.draw.circle(self.image, MARIO_YELLOW, (20, body_y + 12), 2)

            # Tirantes
            pygame.draw.line(
                self.image,
                pants_color if self.fire_power else MARIO_BLUE,
                (11, body_y + 8),
                (11, body_y + 4),
                2,
            )
            pygame.draw.line(
                self.image,
                pants_color if self.fire_power else MARIO_BLUE,
                (21, body_y + 8),
                (21, body_y + 4),
                2,
            )

        # BRAZOS (animados según caminar)
        arm_y = body_y + 2
        arm_swing = 0
        if self.running and self.on_ground:
            arm_swing = 2 if self.animation_frame == 0 else -2

        # Brazo izquierdo
        left_arm = pygame.Rect(4, arm_y + arm_swing, 4, 8)
        pygame.draw.rect(self.image, MARIO_SKIN, left_arm)

        # Brazo derecho
        right_arm = pygame.Rect(24, arm_y - arm_swing, 4, 8)
        pygame.draw.rect(self.image, MARIO_SKIN, right_arm)

        # Mano con guante
        pygame.draw.circle(self.image, WHITE, (6, arm_y + arm_swing + 8), 2)
        pygame.draw.circle(self.image, WHITE, (26, arm_y - arm_swing + 8), 2)

        # PIERNAS (animadas según caminar)
        leg_y = body_y + 12 if self.state == STATE_SMALL else body_y + 20
        leg_offset = 0

        if self.running and self.on_ground:
            leg_offset = 2 if self.animation_frame == 1 else -2

        # Pierna izquierda
        left_leg = pygame.Rect(10, leg_y + leg_offset, 4, 8)
        pygame.draw.rect(
            self.image, pants_color if self.fire_power else MARIO_BLUE, left_leg
        )

        # Pierna derecha
        right_leg = pygame.Rect(18, leg_y - leg_offset, 4, 8)
        pygame.draw.rect(
            self.image, pants_color if self.fire_power else MARIO_BLUE, right_leg
        )

        # ZAPATOS
        shoe_y = leg_y + 8
        # Zapato izquierdo
        pygame.draw.ellipse(self.image, MARIO_BROWN, (8, shoe_y, 8, 4))
        # Zapato derecho
        pygame.draw.ellipse(self.image, MARIO_BROWN, (16, shoe_y, 8, 4))

        # Voltear imagen si mira a la izquierda
        if not self.facing_right:
            self.image = pygame.transform.flip(self.image, True, False)


class Fireball(pygame.sprite.Sprite):
    """Bola de fuego que dispara Mario"""

    def __init__(self, x, y, facing_right):
        super().__init__()
        self.image = pygame.Surface((12, 12), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        self.vel_x = 8 if facing_right else -8
        self.vel_y = -3
        self.gravity = 0.5
        self.bounces = 0
        self.max_bounces = 3

        self.animation = 0
        self.draw()

    def update(self, platforms):
        """Actualizar fireball"""
        self.vel_y += self.gravity
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y

        # Rebotar en plataformas
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for platform in hits:
            if self.vel_y > 0:
                self.rect.bottom = platform.rect.top
                self.vel_y = -5
                self.bounces += 1

        # Eliminar después de muchos rebotes
        if self.bounces > self.max_bounces:
            self.kill()

        # Eliminar si sale de pantalla
        if self.rect.x < -20 or self.rect.x > SCREEN_WIDTH + 20:
            self.kill()

        self.animation = (self.animation + 1) % 20
        self.draw()

    def draw(self):
        """Dibujar fireball animada"""
        self.image.fill((0, 0, 0, 0))

        # Núcleo
        pygame.draw.circle(self.image, WHITE, (6, 6), 5)
        pygame.draw.circle(self.image, ORANGE, (6, 6), 4)
        pygame.draw.circle(self.image, RED, (6, 6), 3)
        pygame.draw.circle(self.image, YELLOW, (6, 6), 2)

        # Efecto de rotación
        angle = self.animation * 18  # 360/20
        for i in range(4):
            offset_angle = angle + i * 90
            offset_x = int(4 * math.cos(math.radians(offset_angle)))
            offset_y = int(4 * math.sin(math.radians(offset_angle)))
            pygame.draw.circle(self.image, YELLOW, (6 + offset_x, 6 + offset_y), 1)
