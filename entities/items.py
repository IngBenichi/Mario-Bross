"""
Items y power-ups: Monedas, Bloques, Super Mushroom, Fire Flower, Star
"""

import pygame
import math
import random
from config import *


class Item(pygame.sprite.Sprite):
    """Clase base para items"""

    def __init__(self, x, y, item_type):
        super().__init__()
        self.type = item_type
        self.vel_x = 0
        self.vel_y = 0
        self.gravity = GRAVITY

    def apply_physics(self, platforms):
        """Aplicar física básica"""
        self.vel_y += self.gravity
        self.rect.y += self.vel_y

        # Colisión con plataformas
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for platform in hits:
            if self.vel_y > 0:
                self.rect.bottom = platform.rect.top
                self.vel_y = 0


class Coin(Item):
    """Moneda coleccionable"""

    def __init__(self, x, y, animated=True):
        super().__init__(x, y, ITEM_COIN)
        self.width = 24
        self.height = 24
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.animated = animated
        self.animation_frame = 0
        self.animation_timer = 0
        self.rotation = 0

        self.draw()

    def update(self):
        """Actualizar moneda"""
        if self.animated:
            self.animation_timer += 1
            if self.animation_timer >= 3:
                self.animation_frame = (self.animation_frame + 1) % 8
                self.animation_timer = 0
                self.rotation = self.animation_frame * 45

        self.draw()

    def draw(self):
        """Dibujar moneda con efecto 3D"""
        self.image.fill((0, 0, 0, 0))

        # Calcular ancho para efecto de rotación
        scale = abs(math.cos(math.radians(self.rotation)))
        width = max(4, int(20 * scale))

        # Centro
        center_x = 12
        center_y = 12

        # Moneda principal
        pygame.draw.ellipse(self.image, GOLD, (center_x - width // 2, 2, width, 20))

        # Borde oscuro
        pygame.draw.ellipse(
            self.image, ORANGE, (center_x - width // 2, 2, width, 20), 2
        )

        # Símbolo $ (solo visible cuando está de frente)
        if scale > 0.3:
            font = pygame.font.Font(None, 20)
            text = font.render("$", True, ORANGE)
            text_rect = text.get_rect(center=(center_x, center_y))
            # Escalar texto según rotación
            scaled_width = max(1, int(text.get_width() * scale))
            if scaled_width > 1:
                scaled_text = pygame.transform.scale(
                    text, (scaled_width, text.get_height())
                )
                scaled_rect = scaled_text.get_rect(center=(center_x, center_y))
                self.image.blit(scaled_text, scaled_rect)


class Mushroom(Item):
    """Super Mushroom - hace crecer a Mario"""

    def __init__(self, x, y):
        super().__init__(x, y, ITEM_MUSHROOM)
        self.width = 32
        self.height = 32
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.vel_x = MUSHROOM_SPEED
        self.spawning = True
        self.spawn_y = y
        self.target_y = y - 32

        self.draw()

    def update(self, platforms):
        """Actualizar hongo"""
        if self.spawning:
            # Aparecer del bloque
            self.rect.y -= 1
            if self.rect.y <= self.target_y:
                self.spawning = False
        else:
            # Movimiento normal
            self.rect.x += self.vel_x
            self.apply_physics(platforms)

            # Cambiar dirección en bordes
            if self.rect.left < 0 or self.rect.right > SCREEN_WIDTH:
                self.vel_x *= -1

        self.draw()

    def draw(self):
        """Dibujar Super Mushroom"""
        self.image.fill((0, 0, 0, 0))

        # Tallo (blanco)
        pygame.draw.rect(self.image, WHITE, (10, 16, 12, 16))
        pygame.draw.ellipse(self.image, WHITE, (8, 26, 16, 12))

        # Sombrero (rojo con puntos blancos)
        pygame.draw.ellipse(self.image, RED, (2, 4, 28, 20))
        pygame.draw.ellipse(self.image, DARK_BROWN, (2, 4, 28, 8))

        # Puntos blancos
        pygame.draw.circle(self.image, WHITE, (10, 12), 4)
        pygame.draw.circle(self.image, WHITE, (22, 12), 4)
        pygame.draw.circle(self.image, WHITE, (16, 18), 3)

        # Ojos
        pygame.draw.ellipse(self.image, BLACK, (10, 18, 4, 6))
        pygame.draw.ellipse(self.image, BLACK, (18, 18, 4, 6))
        pygame.draw.circle(self.image, WHITE, (11, 20), 1)
        pygame.draw.circle(self.image, WHITE, (19, 20), 1)


class FireFlower(Item):
    """Fire Flower - otorga poder de fuego"""

    def __init__(self, x, y):
        super().__init__(x, y, ITEM_FIRE_FLOWER)
        self.width = 32
        self.height = 32
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.spawning = True
        self.spawn_y = y
        self.target_y = y - 32

        self.animation_frame = 0
        self.animation_timer = 0

        self.draw()

    def update(self, platforms=None):
        """Actualizar flor de fuego"""
        if self.spawning:
            self.rect.y -= 1
            if self.rect.y <= self.target_y:
                self.spawning = False

        # Animación
        self.animation_timer += 1
        if self.animation_timer >= 8:
            self.animation_frame = (self.animation_frame + 1) % 4
            self.animation_timer = 0

        self.draw()

    def draw(self):
        """Dibujar Fire Flower"""
        self.image.fill((0, 0, 0, 0))

        # Tallo verde
        pygame.draw.rect(self.image, PIPE_GREEN, (14, 16, 4, 16))

        # Hojas
        leaf_points_left = [(14, 20), (8, 24), (14, 26)]
        leaf_points_right = [(18, 20), (24, 24), (18, 26)]
        pygame.draw.polygon(self.image, DARK_GREEN, leaf_points_left)
        pygame.draw.polygon(self.image, DARK_GREEN, leaf_points_right)

        # Pétalos (colores alternados con animación)
        colors = [RED, ORANGE, YELLOW, WHITE]
        petal_angles = [0, 90, 180, 270]

        center_x, center_y = 16, 12

        for i, angle in enumerate(petal_angles):
            # Rotar colores según frame de animación
            color_index = (i + self.animation_frame) % 4
            color = colors[color_index]

            # Calcular posición del pétalo
            rad = math.radians(angle)
            petal_x = center_x + int(8 * math.cos(rad))
            petal_y = center_y + int(8 * math.sin(rad))

            # Dibujar pétalo
            pygame.draw.circle(self.image, color, (petal_x, petal_y), 6)
            pygame.draw.circle(self.image, ORANGE, (petal_x, petal_y), 6, 1)

        # Centro de la flor
        pygame.draw.circle(self.image, YELLOW, (center_x, center_y), 5)
        pygame.draw.circle(self.image, ORANGE, (center_x, center_y), 5, 1)

        # Ojos amigables
        pygame.draw.circle(self.image, BLACK, (13, 11), 1)
        pygame.draw.circle(self.image, BLACK, (19, 11), 1)


class Star(Item):
    """Super Star - invencibilidad"""

    def __init__(self, x, y):
        super().__init__(x, y, ITEM_STAR)
        self.width = 28
        self.height = 28
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.vel_x = STAR_SPEED
        self.vel_y = -8
        self.bounce_power = -12

        self.spawning = True
        self.spawn_y = y
        self.target_y = y - 32

        self.rotation = 0
        self.color_index = 0
        self.color_timer = 0

        self.draw()

    def update(self, platforms):
        """Actualizar estrella"""
        if self.spawning:
            self.rect.y -= 2
            if self.rect.y <= self.target_y:
                self.spawning = False
        else:
            # Movimiento
            self.rect.x += self.vel_x
            self.apply_physics(platforms)

            # Rebotar
            hits = pygame.sprite.spritecollide(self, platforms, False)
            for platform in hits:
                if self.vel_y > 0:
                    self.rect.bottom = platform.rect.top
                    self.vel_y = self.bounce_power

            # Cambiar dirección en bordes
            if self.rect.left < 0 or self.rect.right > SCREEN_WIDTH:
                self.vel_x *= -1

        # Rotación
        self.rotation = (self.rotation + 6) % 360

        # Cambio de color
        self.color_timer += 1
        if self.color_timer >= 5:
            self.color_index = (self.color_index + 1) % 6
            self.color_timer = 0

        self.draw()

    def draw(self):
        """Dibujar estrella con efecto arcoíris"""
        self.image.fill((0, 0, 0, 0))

        # Colores del arcoíris
        colors = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
        current_color = colors[self.color_index]
        next_color = colors[(self.color_index + 1) % 6]

        # Dibujar estrella de 5 puntas
        center_x, center_y = 14, 14
        outer_radius = 12
        inner_radius = 5
        points = []

        for i in range(10):
            angle = math.radians(i * 36 - 90 + self.rotation)
            radius = outer_radius if i % 2 == 0 else inner_radius
            x = center_x + int(radius * math.cos(angle))
            y = center_y + int(radius * math.sin(angle))
            points.append((x, y))

        # Dibujar estrella
        pygame.draw.polygon(self.image, current_color, points)
        pygame.draw.polygon(self.image, next_color, points, 2)

        # Brillo en el centro
        pygame.draw.circle(self.image, WHITE, (center_x, center_y), 3)

        # Ojos lindos
        pygame.draw.circle(self.image, BLACK, (11, 13), 1)
        pygame.draw.circle(self.image, BLACK, (17, 13), 1)


class OneUpMushroom(Item):
    """1-Up Mushroom - vida extra"""

    def __init__(self, x, y):
        super().__init__(x, y, ITEM_1UP)
        self.width = 32
        self.height = 32
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.vel_x = MUSHROOM_SPEED
        self.spawning = True
        self.spawn_y = y
        self.target_y = y - 32

        self.draw()

    def update(self, platforms):
        """Actualizar 1-Up"""
        if self.spawning:
            self.rect.y -= 1
            if self.rect.y <= self.target_y:
                self.spawning = False
        else:
            self.rect.x += self.vel_x
            self.apply_physics(platforms)

            if self.rect.left < 0 or self.rect.right > SCREEN_WIDTH:
                self.vel_x *= -1

        self.draw()

    def draw(self):
        """Dibujar 1-Up Mushroom (verde)"""
        self.image.fill((0, 0, 0, 0))

        # Tallo (blanco)
        pygame.draw.rect(self.image, WHITE, (10, 16, 12, 16))
        pygame.draw.ellipse(self.image, WHITE, (8, 26, 16, 12))

        # Sombrero (verde con puntos blancos)
        pygame.draw.ellipse(self.image, GREEN, (2, 4, 28, 20))
        pygame.draw.ellipse(self.image, DARK_GREEN, (2, 4, 28, 8))

        # Puntos blancos (patrón de 1-UP)
        pygame.draw.circle(self.image, WHITE, (10, 12), 4)
        pygame.draw.circle(self.image, WHITE, (22, 12), 4)
        pygame.draw.circle(self.image, WHITE, (16, 18), 3)

        # Ojos felices
        pygame.draw.ellipse(self.image, BLACK, (10, 18, 4, 6))
        pygame.draw.ellipse(self.image, BLACK, (18, 18, 4, 6))
        pygame.draw.circle(self.image, WHITE, (11, 20), 1)
        pygame.draw.circle(self.image, WHITE, (19, 20), 1)


class Block(pygame.sprite.Sprite):
    """Bloque base"""

    def __init__(self, x, y, block_type):
        super().__init__()
        self.type = block_type
        self.width = 40
        self.height = 40
        self.image = pygame.Surface((self.width, self.height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.hit_animation = False
        self.hit_offset = 0
        self.hit_timer = 0

        self.contents = None
        self.used = False

    def hit(self):
        """Golpear bloque desde abajo"""
        if not self.used:
            self.hit_animation = True
            self.hit_timer = 10
            return True
        return False

    def update(self):
        """Actualizar animación de golpe"""
        if self.hit_animation:
            if self.hit_timer > 5:
                self.hit_offset = -8
            else:
                self.hit_offset = 0

            self.hit_timer -= 1
            if self.hit_timer <= 0:
                self.hit_animation = False
                self.hit_offset = 0


class BrickBlock(Block):
    """Bloque de ladrillo"""

    def __init__(self, x, y, breakable=True):
        super().__init__(x, y, BLOCK_BRICK)
        self.breakable = breakable
        self.draw()

    def hit(self):
        """Golpear ladrillo"""
        if super().hit():
            if self.breakable:
                # Romper bloque (puede crear partículas aquí)
                self.kill()
                return True
        return False

    def draw(self):
        """Dibujar bloque de ladrillo"""
        self.image.fill(BRICK_COLOR)

        # Patrón de ladrillos
        brick_width = 18
        brick_height = 12

        # Fila 1
        pygame.draw.rect(self.image, BRICK_DARK, (1, 1, brick_width, brick_height), 1)
        pygame.draw.rect(self.image, BRICK_DARK, (21, 1, brick_width, brick_height), 1)

        # Fila 2
        pygame.draw.rect(self.image, BRICK_DARK, (1, 14, brick_width, brick_height), 1)
        pygame.draw.rect(self.image, BRICK_DARK, (21, 14, brick_width, brick_height), 1)

        # Fila 3
        pygame.draw.rect(self.image, BRICK_DARK, (1, 27, brick_width, brick_height), 1)
        pygame.draw.rect(self.image, BRICK_DARK, (21, 27, brick_width, brick_height), 1)

        # Líneas de mortero
        pygame.draw.line(self.image, BRICK_DARK, (0, 13), (40, 13), 2)
        pygame.draw.line(self.image, BRICK_DARK, (0, 26), (40, 26), 2)
        pygame.draw.line(self.image, BRICK_DARK, (20, 0), (20, 13), 2)
        pygame.draw.line(self.image, BRICK_DARK, (20, 26), (20, 40), 2)


class QuestionBlock(Block):
    """Bloque de pregunta con item"""

    def __init__(self, x, y, contents=ITEM_COIN):
        super().__init__(x, y, BLOCK_QUESTION)
        self.contents = contents
        self.animation_frame = 0
        self.animation_timer = 0
        self.draw()

    def hit(self):
        """Golpear bloque de pregunta"""
        if super().hit() and not self.used:
            self.used = True
            return self.contents
        return None

    def update(self):
        """Actualizar animación"""
        super().update()

        if not self.used:
            self.animation_timer += 1
            if self.animation_timer >= 15:
                self.animation_frame = (self.animation_frame + 1) % 3
                self.animation_timer = 0

        self.draw()

    def draw(self):
        """Dibujar bloque de pregunta"""
        if self.used:
            # Bloque usado (marrón)
            self.image.fill(BROWN)
            pygame.draw.rect(self.image, DARK_BROWN, (0, 0, 40, 40), 3)
        else:
            # Bloque activo (amarillo animado)
            colors = [QUESTION_COLOR, GOLD, YELLOW]
            color = colors[self.animation_frame]

            self.image.fill(color)

            # Borde
            pygame.draw.rect(self.image, ORANGE, (0, 0, 40, 40), 3)

            # Símbolo de pregunta
            font = pygame.font.Font(None, 36)
            text = font.render("?", True, WHITE)
            text_rect = text.get_rect(center=(20, 20))
            self.image.blit(text, text_rect)

            # Puntos decorativos en las esquinas
            pygame.draw.circle(self.image, WHITE, (5, 5), 2)
            pygame.draw.circle(self.image, WHITE, (35, 5), 2)
            pygame.draw.circle(self.image, WHITE, (5, 35), 2)
            pygame.draw.circle(self.image, WHITE, (35, 35), 2)


class GroundBlock(Block):
    """Bloque de suelo/plataforma"""

    def __init__(self, x, y):
        super().__init__(x, y, BLOCK_GROUND)
        self.draw()

    def hit(self):
        """El suelo no se puede golpear"""
        return False

    def draw(self):
        """Dibujar bloque de suelo"""
        self.image.fill(GROUND_COLOR)

        # Patrón de tierra
        for i in range(0, 40, 8):
            for j in range(0, 40, 8):
                if (i + j) % 16 == 0:
                    pygame.draw.rect(self.image, BRICK_DARK, (i, j, 8, 8))

        # Borde
        pygame.draw.rect(self.image, BRICK_DARK, (0, 0, 40, 40), 2)


class Pipe(pygame.sprite.Sprite):
    """Tubería (puede tener Piranha Plant)"""

    def __init__(self, x, y, height=2, has_piranha=False):
        super().__init__()
        self.width = 80
        self.height = height * 40
        self.image = pygame.Surface((self.width, self.height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.has_piranha = has_piranha
        self.draw()

    def draw(self):
        """Dibujar tubería verde"""
        # Cuerpo de la tubería
        pygame.draw.rect(self.image, PIPE_GREEN, (8, 16, 64, self.height - 16))
        pygame.draw.rect(self.image, PIPE_DARK_GREEN, (12, 16, 56, self.height - 16))

        # Borde superior (más ancho)
        pygame.draw.rect(self.image, PIPE_GREEN, (0, 0, 80, 20))
        pygame.draw.rect(self.image, PIPE_DARK_GREEN, (4, 4, 72, 12))

        # Sombras
        pygame.draw.rect(self.image, PIPE_DARK_GREEN, (8, 16, 4, self.height - 16))
        pygame.draw.rect(self.image, PIPE_DARK_GREEN, (68, 16, 4, self.height - 16))

        # Borde superior brillante
        pygame.draw.rect(self.image, LIGHT_GREEN, (4, 4, 72, 4))
