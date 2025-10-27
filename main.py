"""
Super Mario Bros - PyGame Edition
Juego completo y modularizado de Super Mario Bros

Estructura del proyecto:
- main.py: Loop principal del juego
- config.py: Configuración y constantes
- entities/: Jugador, enemigos, items
- levels/: Sistema de niveles
- utils/: Utilidades (cámara, HUD, partículas)
"""

import pygame
import sys
from config import *
from entities.player import Player
from levels.level_manager import World1_1, World1_2, World1_3
from utils.camera import Camera
from utils.hud import HUD
from utils.particles import ParticleSystem

# Inicialización de Pygame
pygame.init()

# Pantalla
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()


class GameState:
    """Gestiona los estados del juego"""

    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    LEVEL_COMPLETE = "level_complete"
    GAME_OVER = "game_over"


class Game:
    """Clase principal del juego"""

    def __init__(self):
        self.state = GameState.MENU
        self.current_level_index = 0
        self.levels = [World1_1(), World1_2(), World1_3()]
        self.current_level = None

        self.player = None
        self.camera = None
        self.hud = HUD()
        self.particle_system = ParticleSystem()

        self.level_time = LEVEL_TIME
        self.time_counter = 0
        self.paused = False

        self.level_complete_timer = 0
        self.time_bonus = 0

    def start_level(self, level_index=0):
        """Iniciar nivel"""
        self.current_level_index = level_index
        self.current_level = self.levels[level_index]
        self.player = Player(100, 400)
        self.camera = Camera(self.current_level.width, SCREEN_HEIGHT)
        self.level_time = LEVEL_TIME
        self.time_counter = 0
        self.particle_system.clear()
        self.state = GameState.PLAYING

        # Configurar mundo en HUD
        worlds = [WORLD_1_1, WORLD_1_2, WORLD_1_3]
        self.hud.world = worlds[level_index]

    def next_level(self):
        """Avanzar al siguiente nivel"""
        self.current_level_index += 1
        if self.current_level_index < len(self.levels):
            self.start_level(self.current_level_index)
        else:
            # Juego completado
            self.state = GameState.MENU

    def restart_level(self):
        """Reiniciar nivel actual"""
        self.start_level(self.current_level_index)

    def handle_events(self):
        """Manejar eventos del teclado"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                # Menú principal
                if self.state == GameState.MENU:
                    if event.key == pygame.K_SPACE:
                        self.start_level(0)
                    elif event.key == pygame.K_ESCAPE:
                        return False

                # Jugando
                elif self.state == GameState.PLAYING:
                    if event.key == pygame.K_ESCAPE:
                        self.state = GameState.MENU
                    elif event.key == pygame.K_p:
                        self.state = GameState.PAUSED

                # Pausado
                elif self.state == GameState.PAUSED:
                    if event.key == pygame.K_p:
                        self.state = GameState.PLAYING
                    elif event.key == pygame.K_ESCAPE:
                        self.state = GameState.MENU

                # Nivel completado
                elif self.state == GameState.LEVEL_COMPLETE:
                    if event.key == pygame.K_SPACE:
                        self.next_level()

                # Game Over
                elif self.state == GameState.GAME_OVER:
                    if event.key == pygame.K_r:
                        self.restart_level()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = GameState.MENU

        return True

    def update(self):
        """Actualizar lógica del juego"""
        if self.state == GameState.PLAYING:
            # Actualizar tiempo
            self.time_counter += 1
            if self.time_counter >= FPS:
                self.level_time -= 1
                self.time_counter = 0

            # Game over por tiempo
            if self.level_time <= 0:
                self.player.lives = 0
                self.state = GameState.GAME_OVER
                return

            # Actualizar nivel
            self.current_level.update()

            # Actualizar jugador
            game_over = self.player.update(
                self.current_level.platforms,
                self.current_level.enemies,
                self.current_level.items,
                self.current_level.blocks,
            )

            if game_over:
                self.state = GameState.GAME_OVER
                return

            # Actualizar fireballs del jugador
            self.player.fireballs.update(self.current_level.platforms)

            # Colisión de fireballs con enemigos
            for fireball in self.player.fireballs:
                enemy_hits = pygame.sprite.spritecollide(
                    fireball, self.current_level.enemies, True
                )
                if enemy_hits:
                    fireball.kill()
                    self.player.score += ENEMY_STOMP_VALUE
                    self.particle_system.add_score(
                        fireball.rect.x, fireball.rect.y, ENEMY_STOMP_VALUE
                    )

            # Actualizar cámara
            self.camera.update(self.player)

            # Actualizar HUD
            self.hud.update(self.player, self.level_time)

            # Actualizar partículas
            self.particle_system.update()

            # Verificar si alcanzó el objetivo del nivel
            if self.player.rect.x >= self.current_level.goal_x:
                self.state = GameState.LEVEL_COMPLETE
                self.level_complete_timer = 0
                self.time_bonus = int(self.level_time) * 50
                self.player.score += self.time_bonus

        elif self.state == GameState.LEVEL_COMPLETE:
            self.level_complete_timer += 1

    def draw(self):
        """Dibujar todo en pantalla"""
        screen.fill(BLACK)

        if self.state == GameState.MENU:
            self.hud.draw_main_menu(screen)

        elif self.state in [
            GameState.PLAYING,
            GameState.PAUSED,
            GameState.LEVEL_COMPLETE,
        ]:
            # Dibujar nivel con cámara
            self.current_level.draw(screen, self.camera)

            # Dibujar jugador
            player_pos = self.camera.apply(self.player)
            screen.blit(self.player.image, player_pos)

            # Dibujar fireballs
            for fireball in self.player.fireballs:
                fireball_pos = self.camera.apply(fireball)
                screen.blit(fireball.image, fireball_pos)

            # Dibujar partículas
            self.particle_system.draw(screen, int(self.camera.offset_x))

            # Dibujar HUD
            self.hud.draw(screen)

            # Overlay de pausa
            if self.state == GameState.PAUSED:
                self.hud.draw_pause(screen)

            # Pantalla de nivel completado
            if self.state == GameState.LEVEL_COMPLETE:
                self.hud.draw_level_complete(screen, self.player.score, self.time_bonus)

        elif self.state == GameState.GAME_OVER:
            # Dibujar última escena congelada
            self.current_level.draw(screen, self.camera)
            player_pos = self.camera.apply(self.player)
            screen.blit(self.player.image, player_pos)

            # Overlay de game over
            self.hud.draw_game_over(screen, self.player.score)

        pygame.display.flip()

    def run(self):
        """Loop principal del juego"""
        running = True

        while running:
            clock.tick(FPS)

            running = self.handle_events()
            self.update()
            self.draw()

        pygame.quit()
        sys.exit()


def main():
    """Función principal"""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
