"""
HUD (Heads-Up Display) - Interfaz de usuario
"""

import pygame
from config import *


class HUD:
    """Sistema de interfaz de usuario"""

    def __init__(self):
        self.font_large = pygame.font.Font(None, 36)
        self.font_medium = pygame.font.Font(None, 28)
        self.font_small = pygame.font.Font(None, 24)

        self.score = 0
        self.coins = 0
        self.world = "1-1"
        self.time = LEVEL_TIME
        self.lives = PLAYER_MAX_LIVES

        self.time_warning = False
        self.time_timer = 0

    def update(self, player, level_time):
        """Actualizar HUD con información del jugador"""
        self.score = player.score
        self.coins = player.coins
        self.lives = player.lives
        self.time = level_time

        # Advertencia de tiempo
        if self.time < 30:
            self.time_warning = True
            self.time_timer += 1
        else:
            self.time_warning = False

    def draw(self, screen):
        """Dibujar HUD en pantalla"""
        # Fondo semi-transparente para mejor lectura
        hud_bg = pygame.Surface((SCREEN_WIDTH, 50))
        hud_bg.fill(BLACK)
        hud_bg.set_alpha(128)
        screen.blit(hud_bg, (0, 0))

        # MARIO (nombre)
        mario_text = self.font_medium.render("MARIO", True, WHITE)
        screen.blit(mario_text, (10, 10))

        # Puntuación
        score_text = self.font_large.render(str(self.score).zfill(6), True, WHITE)
        screen.blit(score_text, (10, 30))

        # Monedas
        coin_icon = self.draw_coin_icon()
        screen.blit(coin_icon, (150, 15))
        coins_text = self.font_medium.render(f"x {self.coins:02d}", True, WHITE)
        screen.blit(coins_text, (175, 15))

        # Mundo
        world_label = self.font_small.render("WORLD", True, WHITE)
        screen.blit(world_label, (280, 10))
        world_text = self.font_large.render(self.world, True, WHITE)
        screen.blit(world_text, (290, 28))

        # Tiempo
        time_label = self.font_small.render("TIME", True, WHITE)
        screen.blit(time_label, (400, 10))

        # Parpadear si queda poco tiempo
        time_color = WHITE
        if self.time_warning and self.time_timer % 20 < 10:
            time_color = RED

        time_text = self.font_large.render(
            str(int(self.time)).zfill(3), True, time_color
        )
        screen.blit(time_text, (400, 28))

        # Vidas (esquina superior derecha)
        lives_icon = self.draw_life_icon()
        screen.blit(lives_icon, (SCREEN_WIDTH - 80, 15))
        lives_text = self.font_medium.render(f"x {self.lives}", True, WHITE)
        screen.blit(lives_text, (SCREEN_WIDTH - 50, 15))

    def draw_coin_icon(self):
        """Dibujar icono de moneda"""
        icon = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(icon, GOLD, (10, 10), 9)
        pygame.draw.circle(icon, ORANGE, (10, 10), 9, 2)
        pygame.draw.circle(icon, YELLOW, (10, 10), 5)
        return icon

    def draw_life_icon(self):
        """Dibujar icono de vida (mini Mario)"""
        icon = pygame.Surface((24, 24), pygame.SRCALPHA)

        # Gorra
        pygame.draw.circle(icon, MARIO_RED, (12, 8), 8)
        pygame.draw.circle(icon, WHITE, (12, 8), 3)

        # Cara
        pygame.draw.circle(icon, MARIO_SKIN, (12, 14), 6)

        # Ojos
        pygame.draw.circle(icon, BLACK, (10, 13), 1)
        pygame.draw.circle(icon, BLACK, (14, 13), 1)

        # Bigote
        pygame.draw.line(icon, BLACK, (10, 16), (14, 16), 1)

        # Cuerpo
        pygame.draw.rect(icon, MARIO_BLUE, (8, 18, 8, 6))

        return icon

    def draw_game_over(self, screen, final_score):
        """Pantalla de Game Over"""
        # Overlay oscuro
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(200)
        screen.blit(overlay, (0, 0))

        # Texto principal
        game_over_font = pygame.font.Font(None, 72)
        game_over_text = game_over_font.render("GAME OVER", True, RED)
        game_over_rect = game_over_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
        )
        screen.blit(game_over_text, game_over_rect)

        # Puntuación final
        score_text = self.font_large.render(f"FINAL SCORE: {final_score}", True, WHITE)
        score_rect = score_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20)
        )
        screen.blit(score_text, score_rect)

        # Instrucciones
        restart_text = self.font_medium.render("Press R to Restart", True, YELLOW)
        restart_rect = restart_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70)
        )
        screen.blit(restart_text, restart_rect)

        menu_text = self.font_small.render("Press ESC for Main Menu", True, WHITE)
        menu_rect = menu_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 110)
        )
        screen.blit(menu_text, menu_rect)

    def draw_level_complete(self, screen, score, time_bonus):
        """Pantalla de nivel completado"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(150)
        screen.blit(overlay, (0, 0))

        # Panel central
        panel = pygame.Surface((400, 300))
        panel.fill((50, 50, 50))
        pygame.draw.rect(panel, WHITE, (0, 0, 400, 300), 3)
        panel_rect = panel.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(panel, panel_rect)

        # Título
        title_font = pygame.font.Font(None, 48)
        title = title_font.render("LEVEL COMPLETE!", True, YELLOW)
        title_rect = title.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100)
        )
        screen.blit(title, title_rect)

        # Detalles
        y_offset = SCREEN_HEIGHT // 2 - 40

        # Puntuación
        score_label = self.font_medium.render("Score:", True, WHITE)
        screen.blit(score_label, (SCREEN_WIDTH // 2 - 120, y_offset))
        score_value = self.font_medium.render(str(score), True, WHITE)
        screen.blit(score_value, (SCREEN_WIDTH // 2 + 20, y_offset))

        # Bonus de tiempo
        y_offset += 40
        time_label = self.font_medium.render("Time Bonus:", True, WHITE)
        screen.blit(time_label, (SCREEN_WIDTH // 2 - 120, y_offset))
        time_value = self.font_medium.render(str(time_bonus), True, YELLOW)
        screen.blit(time_value, (SCREEN_WIDTH // 2 + 20, y_offset))

        # Total
        y_offset += 50
        pygame.draw.line(
            screen,
            WHITE,
            (SCREEN_WIDTH // 2 - 120, y_offset - 10),
            (SCREEN_WIDTH // 2 + 120, y_offset - 10),
            2,
        )
        total_label = self.font_large.render("TOTAL:", True, GOLD)
        screen.blit(total_label, (SCREEN_WIDTH // 2 - 120, y_offset))
        total_value = self.font_large.render(str(score + time_bonus), True, GOLD)
        screen.blit(total_value, (SCREEN_WIDTH // 2 + 20, y_offset))

        # Continuar
        y_offset += 60
        continue_text = self.font_small.render(
            "Press SPACE to continue...", True, GREEN
        )
        continue_rect = continue_text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
        screen.blit(continue_text, continue_rect)

    def draw_pause(self, screen):
        """Pantalla de pausa"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(128)
        screen.blit(overlay, (0, 0))

        # Texto
        pause_font = pygame.font.Font(None, 72)
        pause_text = pause_font.render("PAUSED", True, WHITE)
        pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(pause_text, pause_rect)

        # Instrucciones
        continue_text = self.font_medium.render("Press P to Continue", True, YELLOW)
        continue_rect = continue_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60)
        )
        screen.blit(continue_text, continue_rect)

    def draw_main_menu(self, screen):
        """Menú principal"""
        screen.fill(SKY_BLUE)

        # Título del juego
        title_font = pygame.font.Font(None, 64)
        title = title_font.render("SUPER MARIO BROS", True, RED)
        title_shadow = title_font.render("SUPER MARIO BROS", True, BLACK)
        screen.blit(title_shadow, (SCREEN_WIDTH // 2 - title.get_width() // 2 + 3, 83))
        screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 80))

        subtitle = self.font_large.render("PyGame Edition", True, WHITE)
        screen.blit(subtitle, (SCREEN_WIDTH // 2 - subtitle.get_width() // 2, 150))

        # Opciones
        y_offset = 250
        start_text = self.font_large.render("Press SPACE to Start", True, YELLOW)
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
        screen.blit(start_text, start_rect)

        y_offset += 50
        instructions = [
            "Controls:",
            "Arrow Keys - Move",
            "SPACE - Jump",
            "SHIFT - Sprint",
            "CTRL - Fireball (with power-up)",
            "P - Pause",
            "ESC - Exit",
        ]

        for i, instruction in enumerate(instructions):
            text = self.font_small.render(instruction, True, WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset + i * 25))
            screen.blit(text, text_rect)

        # Decoración - dibujar Mario pixel art simple
        self.draw_menu_mario(screen, 100, 400)

    def draw_menu_mario(self, screen, x, y):
        """Dibujar Mario decorativo en el menú"""
        # Versión simple de Mario para el menú
        mario_surface = pygame.Surface((48, 64), pygame.SRCALPHA)

        # Gorra
        pygame.draw.circle(mario_surface, MARIO_RED, (24, 16), 16)
        pygame.draw.circle(mario_surface, WHITE, (24, 16), 6)

        # Cara
        pygame.draw.ellipse(mario_surface, MARIO_SKIN, (14, 24, 20, 24))

        # Ojos
        pygame.draw.circle(mario_surface, BLACK, (19, 32), 3)
        pygame.draw.circle(mario_surface, BLACK, (29, 32), 3)

        # Bigote
        pygame.draw.arc(mario_surface, BLACK, (16, 36, 16, 10), 0, 3.14159, 3)

        # Cuerpo
        pygame.draw.rect(mario_surface, MARIO_BLUE, (16, 48, 16, 16))

        screen.blit(mario_surface, (x, y))
