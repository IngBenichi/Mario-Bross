"""
Sistema de cámara con scrolling
"""

import pygame
from config import *


class Camera:
    """Cámara que sigue al jugador"""

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.offset_x = 0
        self.offset_y = 0
        self.target_offset_x = 0
        self.smoothness = 0.1

        # Límites de la cámara
        self.min_x = 0
        self.max_x = width - SCREEN_WIDTH

    def update(self, target):
        """Actualizar posición de la cámara siguiendo al objetivo"""
        # Calcular offset objetivo (mantener jugador en el centro-izquierda)
        self.target_offset_x = target.rect.centerx - SCREEN_WIDTH // 3

        # Suavizar movimiento
        self.offset_x += (self.target_offset_x - self.offset_x) * self.smoothness

        # Limitar cámara dentro del nivel
        self.offset_x = max(self.min_x, min(self.offset_x, self.max_x))

        # La cámara no se mueve verticalmente en Mario clásico
        self.offset_y = 0

    def apply(self, entity):
        """Aplicar offset de cámara a una entidad"""
        return entity.rect.x - int(self.offset_x), entity.rect.y - int(self.offset_y)

    def apply_rect(self, rect):
        """Aplicar offset de cámara a un rectángulo"""
        return pygame.Rect(
            rect.x - int(self.offset_x),
            rect.y - int(self.offset_y),
            rect.width,
            rect.height,
        )

    def reverse(self, pos):
        """Convertir posición de pantalla a posición del mundo"""
        return pos[0] + int(self.offset_x), pos[1] + int(self.offset_y)
