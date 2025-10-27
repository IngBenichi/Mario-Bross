"""
Enemigos del juego: Goomba, Koopa Troopa, Piranha Plant, Bullet Bill
"""

import pygame
import random
import math
from config import *


class Enemy(pygame.sprite.Sprite):
    """Clase base para todos los enemigos"""

    def __init__(self, x, y):
        super().__init__()
        self.start_x = x
        self.start_y = y
        self.vel_x = 0
        self.vel_y = 0
        self.gravity = GRAVITY
        self.alive = True
        self.stomped = False
        self.stomp_timer = 0

    def stomp(self):
        """Ser aplastado por Mario"""
        self.stomped = True
        self.stomp_timer = 30

    def check_edges(self, platform_width=None):
        """Cambiar dirección en bordes"""
        if self.rect.left < 0 or self.rect.right > SCREEN_WIDTH:
            self.vel_x *= -1


class Goomba(Enemy):
    """Enemigo Goomba - Hongo marrón que camina"""

    def __init__(self, x, y):
        super().__init__(x, y)
        self.width = 32
        self.height = 32
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.vel_x = -GOOMBA_SPEED
        self.animation_frame = 0
        self.animation_timer = 0

        self.draw()

    def update(self, platforms):
        """Actualizar Goomba"""
        if self.stomped:
            self.stomp_timer -= 1
            if self.stomp_timer <= 0:
                self.kill()
            self.draw_stomped()
            return

        # Movimiento
        self.rect.x += self.vel_x

        # Gravedad
        self.vel_y += self.gravity
        self.rect.y += self.vel_y

        # Colisión con plataformas
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for platform in hits:
            if self.vel_y > 0:
                self.rect.bottom = platform.rect.top
                self.vel_y = 0

        # Cambiar dirección en bordes
        self.check_edges()

        # Animación
        self.animation_timer += 1
        if self.animation_timer >= 15:
            self.animation_frame = (self.animation_frame + 1) % 2
            self.animation_timer = 0

        self.draw()

    def stomp(self):
        """Ser aplastado"""
        super().stomp()
        self.vel_x = 0

    def draw(self):
        """Dibujar Goomba"""
        self.image.fill((0, 0, 0, 0))

        # Cuerpo principal (hongo)
        body_color = DARK_BROWN
        pygame.draw.ellipse(self.image, body_color, (4, 8, 24, 24))

        # Parte superior (sombrero de hongo)
        cap_color = BROWN
        pygame.draw.ellipse(self.image, cap_color, (2, 0, 28, 18))

        # Manchas en el sombrero
        pygame.draw.ellipse(self.image, DARK_BROWN, (6, 4, 6, 6))
        pygame.draw.ellipse(self.image, DARK_BROWN, (20, 4, 6, 6))

        # Cejas gruesas (expresión enfadada)
        pygame.draw.line(self.image, BLACK, (8, 14), (14, 16), 3)
        pygame.draw.line(self.image, BLACK, (18, 16), (24, 14), 3)

        # Ojos blancos grandes
        eye_offset = 1 if self.animation_frame == 0 else 0
        pygame.draw.ellipse(self.image, WHITE, (8, 16 + eye_offset, 8, 8))
        pygame.draw.ellipse(self.image, WHITE, (16, 16 + eye_offset, 8, 8))

        # Pupilas negras
        pygame.draw.circle(self.image, BLACK, (11, 19 + eye_offset), 3)
        pygame.draw.circle(self.image, BLACK, (19, 19 + eye_offset), 3)

        # Colmillos pequeños
        fang_points_left = [(10, 26), (8, 28), (12, 28)]
        fang_points_right = [(22, 26), (20, 28), (24, 28)]
        pygame.draw.polygon(self.image, WHITE, fang_points_left)
        pygame.draw.polygon(self.image, WHITE, fang_points_right)

        # Pies (animados)
        if self.animation_frame == 0:
            pygame.draw.ellipse(self.image, DARK_BROWN, (6, 28, 8, 4))
            pygame.draw.ellipse(self.image, DARK_BROWN, (18, 30, 8, 4))
        else:
            pygame.draw.ellipse(self.image, DARK_BROWN, (6, 30, 8, 4))
            pygame.draw.ellipse(self.image, DARK_BROWN, (18, 28, 8, 4))

    def draw_stomped(self):
        """Dibujar Goomba aplastado"""
        self.image.fill((0, 0, 0, 0))
        # Goomba plano
        pygame.draw.ellipse(self.image, DARK_BROWN, (4, 20, 24, 12))
        pygame.draw.ellipse(self.image, BROWN, (2, 18, 28, 10))
        # Ojos X
        pygame.draw.line(self.image, BLACK, (8, 22), (12, 26), 2)
        pygame.draw.line(self.image, BLACK, (12, 22), (8, 26), 2)
        pygame.draw.line(self.image, BLACK, (20, 22), (24, 26), 2)
        pygame.draw.line(self.image, BLACK, (24, 22), (20, 26), 2)


class KoopaTroopa(Enemy):
    """Enemigo Koopa Troopa - Tortuga que se puede usar como proyectil"""

    def __init__(self, x, y, color="green"):
        super().__init__(x, y)
        self.color = color
        self.width = 32
        self.height = 40
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.vel_x = -KOOPA_SPEED
        self.in_shell = False
        self.shell_moving = False
        self.shell_speed = 8

        self.animation_frame = 0
        self.animation_timer = 0

        self.draw()

    def update(self, platforms):
        """Actualizar Koopa"""
        if self.stomped and not self.in_shell:
            self.enter_shell()

        # Movimiento
        if self.in_shell and self.shell_moving:
            self.vel_x = self.shell_speed
        elif not self.in_shell:
            pass  # Mantener velocidad normal
        else:
            self.vel_x = 0

        self.rect.x += self.vel_x

        # Gravedad
        self.vel_y += self.gravity
        self.rect.y += self.vel_y

        # Colisión con plataformas
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for platform in hits:
            if self.vel_y > 0:
                self.rect.bottom = platform.rect.top
                self.vel_y = 0

        # Cambiar dirección en bordes
        if self.rect.left < 0:
            self.vel_x = abs(self.vel_x)
        elif self.rect.right > SCREEN_WIDTH:
            self.vel_x = -abs(self.vel_x)

        # Animación
        if not self.in_shell:
            self.animation_timer += 1
            if self.animation_timer >= 15:
                self.animation_frame = (self.animation_frame + 1) % 2
                self.animation_timer = 0

        self.draw()

    def stomp(self):
        """Ser aplastado - entrar en caparazón"""
        if not self.in_shell:
            super().stomp()
            self.in_shell = True
            self.vel_x = 0
            self.height = 28
            old_bottom = self.rect.bottom
            self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            self.rect = self.image.get_rect()
            self.rect.bottom = old_bottom
        else:
            # Activar caparazón
            self.shell_moving = True
            self.shell_speed = 8 if self.vel_x == 0 else -8

    def enter_shell(self):
        """Entrar en el caparazón"""
        self.in_shell = True
        self.vel_x = 0

    def draw(self):
        """Dibujar Koopa Troopa"""
        self.image.fill((0, 0, 0, 0))

        shell_color = PIPE_GREEN if self.color == "green" else RED
        shell_dark = PIPE_DARK_GREEN if self.color == "green" else DARK_BROWN

        if self.in_shell:
            # Solo caparazón
            pygame.draw.ellipse(self.image, shell_color, (4, 4, 24, 20))
            pygame.draw.ellipse(self.image, shell_dark, (8, 8, 16, 12))
            pygame.draw.circle(self.image, WHITE, (16, 14), 6)
            pygame.draw.circle(self.image, shell_dark, (16, 14), 4)
            # Líneas del caparazón
            for i in range(3):
                y = 8 + i * 6
                pygame.draw.line(self.image, shell_dark, (6, y), (26, y), 1)
        else:
            # Koopa completo
            # Caparazón
            pygame.draw.ellipse(self.image, shell_color, (4, 16, 24, 20))
            pygame.draw.ellipse(self.image, shell_dark, (8, 20, 16, 12))

            # Patrón del caparazón
            pygame.draw.circle(self.image, WHITE, (16, 26), 6)
            pygame.draw.circle(self.image, shell_dark, (16, 26), 4)

            # Cabeza
            pygame.draw.ellipse(self.image, YELLOW, (8, 4, 16, 18))

            # Ojos
            pygame.draw.ellipse(self.image, WHITE, (10, 10, 6, 8))
            pygame.draw.ellipse(self.image, WHITE, (16, 10, 6, 8))
            pygame.draw.circle(self.image, BLACK, (12, 14), 2)
            pygame.draw.circle(self.image, BLACK, (18, 14), 2)

            # Hocico
            pygame.draw.ellipse(self.image, YELLOW, (12, 16, 8, 6))
            pygame.draw.circle(self.image, BLACK, (14, 19), 1)
            pygame.draw.circle(self.image, BLACK, (18, 19), 1)

            # Pies (animados)
            foot_y = 36
            if self.animation_frame == 0:
                pygame.draw.ellipse(self.image, YELLOW, (2, foot_y, 10, 6))
                pygame.draw.ellipse(self.image, YELLOW, (20, foot_y - 2, 10, 6))
            else:
                pygame.draw.ellipse(self.image, YELLOW, (2, foot_y - 2, 10, 6))
                pygame.draw.ellipse(self.image, YELLOW, (20, foot_y, 10, 6))


class PiranhaPlant(Enemy):
    """Planta Piraña - Sale de tubería"""

    def __init__(self, x, y, pipe_height=60):
        super().__init__(x, y)
        self.width = 32
        self.height = 48
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.pipe_y = y
        self.extended_y = y - 40
        self.retracted_y = y + 10

        self.extending = True
        self.wait_timer = 0
        self.wait_time = 60

        self.animation_frame = 0
        self.animation_timer = 0

        self.draw()

    def update(self, platforms):
        """Actualizar Planta Piraña"""
        # No usar gravedad

        # Animación de extensión/retracción
        if self.wait_timer > 0:
            self.wait_timer -= 1
        else:
            if self.extending:
                self.rect.y -= PIRANHA_SPEED
                if self.rect.y <= self.extended_y:
                    self.rect.y = self.extended_y
                    self.extending = False
                    self.wait_timer = self.wait_time
            else:
                self.rect.y += PIRANHA_SPEED
                if self.rect.y >= self.retracted_y:
                    self.rect.y = self.retracted_y
                    self.extending = True
                    self.wait_timer = self.wait_time

        # Animación de boca
        self.animation_timer += 1
        if self.animation_timer >= 10:
            self.animation_frame = (self.animation_frame + 1) % 2
            self.animation_timer = 0

        self.draw()

    def stomp(self):
        """Las plantas no se pueden aplastar"""
        pass

    def draw(self):
        """Dibujar Planta Piraña"""
        self.image.fill((0, 0, 0, 0))

        # Tallo
        stem_color = PIPE_GREEN
        pygame.draw.rect(self.image, stem_color, (12, 24, 8, 24))

        # Hojas en el tallo
        leaf_points_left = [(12, 30), (6, 34), (12, 38)]
        leaf_points_right = [(20, 30), (26, 34), (20, 38)]
        pygame.draw.polygon(self.image, DARK_GREEN, leaf_points_left)
        pygame.draw.polygon(self.image, DARK_GREEN, leaf_points_right)

        # Cabeza (boca)
        head_color = RED
        pygame.draw.ellipse(self.image, head_color, (4, 0, 24, 28))

        # Manchas blancas
        pygame.draw.ellipse(self.image, WHITE, (7, 4, 6, 6))
        pygame.draw.ellipse(self.image, WHITE, (19, 4, 6, 6))
        pygame.draw.ellipse(self.image, WHITE, (13, 8, 6, 6))

        # Boca (animada)
        mouth_open = 16 if self.animation_frame == 0 else 8
        # Boca superior
        pygame.draw.arc(self.image, BLACK, (6, 10, 20, mouth_open), 0, 3.14159, 3)

        # Dientes
        if self.animation_frame == 0:
            # Dientes superiores
            for i in range(4):
                tooth_x = 8 + i * 5
                pygame.draw.polygon(
                    self.image,
                    WHITE,
                    [(tooth_x, 14), (tooth_x + 2, 14), (tooth_x + 1, 18)],
                )
            # Dientes inferiores
            for i in range(4):
                tooth_x = 8 + i * 5
                pygame.draw.polygon(
                    self.image,
                    WHITE,
                    [(tooth_x, 22), (tooth_x + 2, 22), (tooth_x + 1, 18)],
                )

        # Labios
        pygame.draw.ellipse(self.image, DARK_BROWN, (8, 20, 16, 6))


class BulletBill(Enemy):
    """Bullet Bill - Bala de cañón"""

    def __init__(self, x, y, direction=LEFT):
        super().__init__(x, y)
        self.width = 32
        self.height = 24
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.direction = direction
        self.vel_x = BULLET_BILL_SPEED * direction
        self.vel_y = 0  # No usa gravedad

        self.draw()

    def update(self, platforms):
        """Actualizar Bullet Bill"""
        # Movimiento recto (sin gravedad)
        self.rect.x += self.vel_x

        # Eliminar si sale de pantalla
        if self.rect.right < 0 or self.rect.left > SCREEN_WIDTH:
            self.kill()

        self.draw()

    def stomp(self):
        """Bullet Bill explota al ser pisado"""
        self.kill()

    def draw(self):
        """Dibujar Bullet Bill"""
        self.image.fill((0, 0, 0, 0))

        # Cuerpo (negro)
        pygame.draw.ellipse(self.image, BLACK, (0, 4, 28, 16))

        # Punta (gris)
        tip_points = [(28, 12), (32, 8), (32, 16)]
        pygame.draw.polygon(self.image, GRAY, tip_points)

        # Base (gris oscuro)
        pygame.draw.rect(self.image, DARK_GRAY, (0, 8, 4, 8))

        # Ojos blancos amenazantes
        pygame.draw.ellipse(self.image, WHITE, (6, 7, 8, 5))
        pygame.draw.ellipse(self.image, WHITE, (6, 13, 8, 5))

        # Pupilas
        pupil_x = 10 if self.direction == RIGHT else 8
        pygame.draw.circle(self.image, BLACK, (pupil_x, 9), 2)
        pygame.draw.circle(self.image, BLACK, (pupil_x, 15), 2)

        # Brazos pequeños
        pygame.draw.rect(self.image, GRAY, (18, 2, 4, 4))
        pygame.draw.rect(self.image, GRAY, (18, 18, 4, 4))

        # Voltear si va a la derecha
        if self.direction == RIGHT:
            self.image = pygame.transform.flip(self.image, True, False)


class BillBlaster(pygame.sprite.Sprite):
    """Cañón que dispara Bullet Bills"""

    def __init__(self, x, y):
        super().__init__()
        self.width = 40
        self.height = 48
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.shoot_timer = 0
        self.shoot_interval = 120  # Dispara cada 2 segundos

        self.draw()

    def update(self, bullet_group):
        """Actualizar cañón y disparar"""
        self.shoot_timer += 1
        if self.shoot_timer >= self.shoot_interval:
            # Disparar Bullet Bill
            bullet = BulletBill(self.rect.right, self.rect.centery - 12, LEFT)
            bullet_group.add(bullet)
            self.shoot_timer = 0

    def draw(self):
        """Dibujar cañón"""
        self.image.fill((0, 0, 0, 0))

        # Base
        pygame.draw.rect(self.image, BLACK, (0, 16, 40, 32))
        pygame.draw.rect(self.image, DARK_GRAY, (2, 18, 36, 28))

        # Tubo del cañón
        pygame.draw.rect(self.image, BLACK, (30, 8, 10, 16))
        pygame.draw.ellipse(self.image, DARK_GRAY, (36, 10, 8, 12))

        # Detalles
        pygame.draw.circle(self.image, GRAY, (20, 32), 8)
        pygame.draw.circle(self.image, DARK_GRAY, (20, 32), 6)
