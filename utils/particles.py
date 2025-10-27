"""
Sistema de partículas para efectos visuales
"""

import pygame
import random
import math
from config import *


class Particle(pygame.sprite.Sprite):
    """Partícula base"""

    def __init__(self, x, y):
        super().__init__()
        self.x = x
        self.y = y
        self.lifetime = 60
        self.age = 0

    def update(self):
        """Actualizar partícula"""
        self.age += 1
        if self.age >= self.lifetime:
            self.kill()


class BrickParticle(Particle):
    """Partícula de ladrillo roto"""

    def __init__(self, x, y):
        super().__init__(x, y)
        self.image = pygame.Surface((8, 8))
        self.image.fill(BRICK_COLOR)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        # Física
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(3, 8)
        self.vel_x = math.cos(angle) * speed
        self.vel_y = math.sin(angle) * speed - random.uniform(5, 10)
        self.gravity = 0.5
        self.rotation = 0
        self.rotation_speed = random.uniform(-15, 15)

        self.lifetime = 90

    def update(self):
        """Actualizar partícula de ladrillo"""
        super().update()

        # Física
        self.vel_y += self.gravity
        self.x += self.vel_x
        self.y += self.vel_y
        self.rotation += self.rotation_speed

        self.rect.center = (int(self.x), int(self.y))

        # Rotar imagen
        original = pygame.Surface((8, 8))
        original.fill(BRICK_COLOR)
        pygame.draw.rect(original, BRICK_DARK, (0, 0, 8, 8), 1)

        self.image = pygame.transform.rotate(original, self.rotation)
        self.rect = self.image.get_rect(center=self.rect.center)

        # Fade out
        if self.age > 60:
            alpha = int(255 * (1 - (self.age - 60) / 30))
            self.image.set_alpha(alpha)


class CoinParticle(Particle):
    """Partícula de moneda (animación al recoger)"""

    def __init__(self, x, y, value=100):
        super().__init__(x, y)
        self.image = pygame.Surface((40, 24), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        self.value = value
        self.vel_y = -3
        self.lifetime = 40

        self.draw()

    def update(self):
        """Actualizar partícula de moneda"""
        super().update()

        self.y += self.vel_y
        self.rect.center = (int(self.x), int(self.y))

        # Fade out
        if self.age > 20:
            alpha = int(255 * (1 - (self.age - 20) / 20))
            self.image.set_alpha(alpha)

        self.draw()

    def draw(self):
        """Dibujar valor de puntos"""
        self.image.fill((0, 0, 0, 0))
        font = pygame.font.Font(None, 20)
        text = font.render(f"+{self.value}", True, WHITE)
        # Sombra
        self.image.blit(font.render(f"+{self.value}", True, BLACK), (1, 1))
        # Texto
        self.image.blit(text, (0, 0))


class ScoreParticle(Particle):
    """Partícula de puntuación (al pisar enemigo, etc)"""

    def __init__(self, x, y, score):
        super().__init__(x, y)
        self.image = pygame.Surface((50, 24), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        self.score = score
        self.vel_y = -2
        self.lifetime = 50

        self.draw()

    def update(self):
        """Actualizar puntuación"""
        super().update()

        self.y += self.vel_y
        self.rect.center = (int(self.x), int(self.y))

        # Fade out
        if self.age > 30:
            alpha = int(255 * (1 - (self.age - 30) / 20))
            self.image.set_alpha(alpha)

    def draw(self):
        """Dibujar puntuación"""
        self.image.fill((0, 0, 0, 0))
        font = pygame.font.Font(None, 22)
        text = font.render(str(self.score), True, YELLOW)
        # Sombra
        self.image.blit(font.render(str(self.score), True, BLACK), (1, 1))
        # Texto
        self.image.blit(text, (0, 0))


class StarParticle(Particle):
    """Partículas brillantes de la estrella"""

    def __init__(self, x, y):
        super().__init__(x, y)
        self.image = pygame.Surface((6, 6), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        # Física
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(1, 3)
        self.vel_x = math.cos(angle) * speed
        self.vel_y = math.sin(angle) * speed

        self.color = random.choice([RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE])
        self.lifetime = 30

        self.draw()

    def update(self):
        """Actualizar partícula de estrella"""
        super().update()

        self.x += self.vel_x
        self.y += self.vel_y
        self.rect.center = (int(self.x), int(self.y))

        # Fade out
        alpha = int(255 * (1 - self.age / self.lifetime))
        self.image.set_alpha(alpha)

    def draw(self):
        """Dibujar estrellita"""
        self.image.fill((0, 0, 0, 0))
        pygame.draw.circle(self.image, self.color, (3, 3), 3)
        pygame.draw.circle(self.image, WHITE, (3, 3), 1)


class FireworkParticle(Particle):
    """Fuegos artificiales al completar nivel"""

    def __init__(self, x, y, color):
        super().__init__(x, y)
        self.image = pygame.Surface((4, 4))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        # Física
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(2, 6)
        self.vel_x = math.cos(angle) * speed
        self.vel_y = math.sin(angle) * speed
        self.gravity = 0.2

        self.color = color
        self.lifetime = 60

    def update(self):
        """Actualizar fuego artificial"""
        super().update()

        self.vel_y += self.gravity
        self.x += self.vel_x
        self.y += self.vel_y
        self.rect.center = (int(self.x), int(self.y))

        # Fade out
        if self.age > 40:
            alpha = int(255 * (1 - (self.age - 40) / 20))
            self.image.set_alpha(alpha)


class JumpDust(Particle):
    """Polvo al saltar o aterrizar"""

    def __init__(self, x, y):
        super().__init__(x, y)
        self.image = pygame.Surface((12, 8), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        self.vel_x = random.uniform(-1, 1)
        self.scale = 1.0
        self.scale_speed = 0.1

        self.lifetime = 20

        self.draw()

    def update(self):
        """Actualizar polvo"""
        super().update()

        self.x += self.vel_x
        self.y -= 0.5
        self.scale += self.scale_speed
        self.rect.center = (int(self.x), int(self.y))

        # Fade out
        alpha = int(255 * (1 - self.age / self.lifetime))
        self.image.set_alpha(alpha)

        self.draw()

    def draw(self):
        """Dibujar nube de polvo"""
        self.image.fill((0, 0, 0, 0))
        size = int(4 * self.scale)
        pygame.draw.circle(self.image, GRAY, (6, 4), size)


class ParticleSystem:
    """Sistema para manejar todas las partículas"""

    def __init__(self):
        self.particles = pygame.sprite.Group()

    def add_brick_break(self, x, y):
        """Añadir explosión de ladrillo"""
        for _ in range(8):
            self.particles.add(BrickParticle(x + 20, y + 20))

    def add_coin_collect(self, x, y, value=100):
        """Añadir efecto de moneda recogida"""
        self.particles.add(CoinParticle(x, y, value))

    def add_score(self, x, y, score):
        """Añadir puntuación flotante"""
        self.particles.add(ScoreParticle(x, y, score))

    def add_star_effect(self, x, y):
        """Añadir efecto de estrella"""
        for _ in range(3):
            self.particles.add(StarParticle(x, y))

    def add_firework(self, x, y):
        """Añadir fuegos artificiales"""
        colors = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE, WHITE]
        color = random.choice(colors)
        for _ in range(20):
            self.particles.add(FireworkParticle(x, y, color))

    def add_jump_dust(self, x, y):
        """Añadir polvo al saltar"""
        for _ in range(3):
            self.particles.add(JumpDust(x, y))

    def update(self):
        """Actualizar todas las partículas"""
        self.particles.update()

    def draw(self, screen, camera_offset=0):
        """Dibujar todas las partículas"""
        for particle in self.particles:
            screen.blit(
                particle.image, (particle.rect.x - camera_offset, particle.rect.y)
            )

    def clear(self):
        """Limpiar todas las partículas"""
        self.particles.empty()
