"""
Sistema de gestión de niveles
"""

import pygame
from config import *
from entities.items import *
from entities.enemies import *


class Level:
    """Clase base para niveles"""

    def __init__(self, width):
        self.width = width
        self.platforms = pygame.sprite.Group()
        self.blocks = pygame.sprite.Group()
        self.items = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()
        self.decorations = pygame.sprite.Group()

        # Grupos especiales
        self.question_blocks = pygame.sprite.Group()
        self.brick_blocks = pygame.sprite.Group()
        self.pipes = pygame.sprite.Group()
        self.bullet_bills = pygame.sprite.Group()
        self.bill_blasters = pygame.sprite.Group()

        self.background_color = SKY_BLUE
        self.goal_x = width - 200

    def update(self):
        """Actualizar todos los elementos del nivel"""
        self.items.update()
        self.coins.update()
        self.question_blocks.update()
        self.brick_blocks.update()
        self.enemies.update(self.platforms)

        # Actualizar Bill Blasters
        for blaster in self.bill_blasters:
            blaster.update(self.bullet_bills)

    def draw(self, screen, camera):
        """Dibujar nivel con offset de cámara"""
        # Fondo
        screen.fill(self.background_color)

        # Dibujar nubes y colinas (decoraciones)
        for decoration in self.decorations:
            screen.blit(decoration.image, camera.apply(decoration))

        # Dibujar elementos del nivel
        for platform in self.platforms:
            screen.blit(platform.image, camera.apply(platform))

        for block in self.blocks:
            screen.blit(block.image, camera.apply(block))

        for pipe in self.pipes:
            screen.blit(pipe.image, camera.apply(pipe))

        for blaster in self.bill_blasters:
            screen.blit(blaster.image, camera.apply(blaster))

        for item in self.items:
            screen.blit(item.image, camera.apply(item))

        for coin in self.coins:
            screen.blit(coin.image, camera.apply(coin))

        for enemy in self.enemies:
            screen.blit(enemy.image, camera.apply(enemy))

        for bullet in self.bullet_bills:
            screen.blit(bullet.image, camera.apply(bullet))

    def add_ground(self, x, y, width):
        """Añadir suelo"""
        for i in range(width // 40):
            block = GroundBlock(x + i * 40, y)
            self.platforms.add(block)
            self.blocks.add(block)

    def add_platform(self, x, y, width):
        """Añadir plataforma flotante"""
        for i in range(width // 40):
            block = GroundBlock(x + i * 40, y)
            self.platforms.add(block)
            self.blocks.add(block)

    def add_brick(self, x, y, breakable=True):
        """Añadir bloque de ladrillo"""
        block = BrickBlock(x, y, breakable)
        self.blocks.add(block)
        self.brick_blocks.add(block)
        if not breakable:
            self.platforms.add(block)

    def add_question_block(self, x, y, contents=ITEM_COIN):
        """Añadir bloque de pregunta"""
        block = QuestionBlock(x, y, contents)
        self.blocks.add(block)
        self.question_blocks.add(block)
        self.platforms.add(block)

    def add_pipe(self, x, y, height=2, has_piranha=False):
        """Añadir tubería"""
        pipe = Pipe(x, y, height, has_piranha)
        self.pipes.add(pipe)
        self.platforms.add(pipe)

        if has_piranha:
            piranha = PiranhaPlant(x + 24, y - 40, height * 40)
            self.enemies.add(piranha)

    def add_coin(self, x, y):
        """Añadir moneda"""
        coin = Coin(x, y)
        self.coins.add(coin)
        self.items.add(coin)

    def add_goomba(self, x, y):
        """Añadir Goomba"""
        goomba = Goomba(x, y)
        self.enemies.add(goomba)

    def add_koopa(self, x, y, color="green"):
        """Añadir Koopa Troopa"""
        koopa = KoopaTroopa(x, y, color)
        self.enemies.add(koopa)

    def add_bill_blaster(self, x, y):
        """Añadir cañón de Bullet Bill"""
        blaster = BillBlaster(x, y)
        self.bill_blasters.add(blaster)
        self.platforms.add(blaster)


class World1_1(Level):
    """Mundo 1-1 - Nivel clásico de inicio"""

    def __init__(self):
        super().__init__(6400)  # Nivel largo
        self.build()

    def build(self):
        """Construir nivel 1-1"""
        # SUELO PRINCIPAL (toda la base del nivel)
        self.add_ground(0, 560, 2400)
        self.add_ground(2600, 560, 1000)
        self.add_ground(3800, 560, 2600)

        # INICIO DEL NIVEL
        # Bloques de pregunta iniciales
        self.add_question_block(240, 360, ITEM_MUSHROOM)
        self.add_question_block(280, 360, ITEM_COIN)
        self.add_question_block(320, 360, ITEM_COIN)

        # Primera formación de ladrillos
        for i in range(8):
            self.add_brick(400 + i * 40, 360)

        # Monedas flotantes
        for i in range(4):
            self.add_coin(460 + i * 40, 300)

        # Enemigos iniciales
        self.add_goomba(500, 520)
        self.add_goomba(620, 520)

        # SECCIÓN DE TUBERÍAS
        # Primera tubería pequeña
        self.add_pipe(800, 480, height=2)

        # Segunda tubería mediana
        self.add_pipe(1000, 440, height=3)

        # Tercera tubería grande
        self.add_pipe(1200, 400, height=4, has_piranha=True)

        # Cuarta tubería con Piranha
        self.add_pipe(1400, 400, height=4, has_piranha=True)

        # ESCALERAS DE BLOQUES
        # Escalera ascendente
        for i in range(4):
            for j in range(i + 1):
                self.add_brick(1600 + i * 40, 520 - j * 40)

        # Plataforma elevada
        self.add_platform(1800, 320, 200)

        # Bloques de pregunta en la plataforma
        self.add_question_block(1840, 280, ITEM_COIN)
        self.add_question_block(1920, 280, ITEM_FIRE_FLOWER)

        # Monedas sobre la plataforma
        for i in range(5):
            self.add_coin(1820 + i * 30, 240)

        # Enemigos cerca de las escaleras
        self.add_koopa(1700, 480, "green")

        # ZONA DE ABISMO
        # Plataformas flotantes
        self.add_platform(2200, 400, 120)
        self.add_platform(2400, 350, 120)

        # Monedas en el aire
        for i in range(3):
            self.add_coin(2240 + i * 40, 320)

        # SECCIÓN MEDIA - Más desafío
        # Bloques múltiples
        for i in range(10):
            self.add_brick(2800 + i * 40, 360)

        # Bloques de pregunta intercalados
        self.add_question_block(2920, 360, ITEM_STAR)
        self.add_question_block(3040, 360, ITEM_COIN)
        self.add_question_block(3160, 360, ITEM_1UP)

        # Grupo de enemigos
        self.add_goomba(2900, 520)
        self.add_goomba(2980, 520)
        self.add_koopa(3100, 520, "red")
        self.add_goomba(3200, 520)

        # FORTALEZA DE BLOQUES
        # Torre de bloques
        for i in range(6):
            for j in range(5):
                self.add_brick(3400 + j * 40, 520 - i * 40)

        # Techo de bloques
        for i in range(8):
            self.add_brick(3600 + i * 40, 240)

        # Monedas debajo del techo
        for i in range(6):
            self.add_coin(3640 + i * 40, 300)

        # SECCIÓN DE BULLET BILLS
        # Cañones
        self.add_bill_blaster(4000, 512)
        self.add_bill_blaster(4200, 472)
        self.add_bill_blaster(4400, 512)

        # Plataformas para esquivar
        self.add_platform(4100, 400, 80)
        self.add_platform(4300, 350, 80)

        # ESCALERA FINAL
        # Escalera descendente
        for i in range(8):
            for j in range(8 - i):
                self.add_brick(4600 + i * 40, 280 + i * 40)

        # Suelo final elevado
        self.add_platform(4920, 480, 400)

        # ZONA FINAL - Castillo/Bandera
        # Poste de bandera (simulado con bloques)
        for i in range(12):
            self.add_brick(5400, 240 + i * 40)

        # Bloques finales
        for i in range(5):
            self.add_question_block(5500 + i * 40, 360, ITEM_COIN)

        # Koopas finales
        self.add_koopa(5300, 440, "green")
        self.add_koopa(5600, 520, "red")

        # CASTILLO (representado con bloques)
        castle_x = 5800
        # Base del castillo
        for i in range(10):
            for j in range(8):
                self.add_brick(castle_x + i * 40, 560 - j * 40, breakable=False)

        # Torres
        for i in range(3):
            self.add_brick(castle_x, 240 - i * 40, breakable=False)
            self.add_brick(castle_x + 360, 240 - i * 40, breakable=False)

        # Bandera en el castillo
        self.add_question_block(castle_x + 180, 200, ITEM_STAR)

        # Decoración - nubes y arbustos
        self.add_clouds()
        self.add_bushes()

    def add_clouds(self):
        """Añadir nubes decorativas"""
        cloud_positions = [
            (100, 100),
            (400, 80),
            (700, 120),
            (1200, 90),
            (1800, 110),
            (2400, 85),
            (3000, 100),
            (3600, 95),
            (4200, 105),
            (4800, 90),
            (5400, 100),
        ]

        for x, y in cloud_positions:
            cloud = Cloud(x, y)
            self.decorations.add(cloud)

    def add_bushes(self):
        """Añadir arbustos decorativos"""
        bush_positions = [
            (200, 540),
            (600, 540),
            (1100, 540),
            (1900, 540),
            (2700, 540),
            (3300, 540),
            (4100, 540),
            (4700, 540),
            (5200, 540),
        ]

        for x, y in bush_positions:
            bush = Bush(x, y)
            self.decorations.add(bush)


class World1_2(Level):
    """Mundo 1-2 - Nivel subterráneo"""

    def __init__(self):
        super().__init__(5000)
        self.background_color = BLACK
        self.build()

    def build(self):
        """Construir nivel 1-2 (subterráneo)"""
        # Suelo completo
        self.add_ground(0, 560, 5000)

        # Techo (plataformas arriba)
        for i in range(5000 // 40):
            if i % 10 < 8:  # Dejar huecos
                block = GroundBlock(i * 40, 0)
                self.platforms.add(block)
                self.blocks.add(block)

        # Laberinto de plataformas
        platforms_design = [
            (200, 400, 160),
            (500, 350, 120),
            (800, 300, 200),
            (1200, 400, 160),
            (1600, 350, 240),
            (2000, 300, 160),
            (2400, 400, 200),
            (2800, 350, 160),
            (3200, 300, 240),
            (3600, 400, 160),
            (4000, 350, 200),
        ]

        for x, y, width in platforms_design:
            self.add_platform(x, y, width)

        # Bloques de pregunta estratégicos
        question_positions = [
            (280, 320, ITEM_MUSHROOM),
            (580, 270, ITEM_FIRE_FLOWER),
            (1280, 320, ITEM_STAR),
            (2080, 220, ITEM_1UP),
            (3280, 220, ITEM_COIN),
        ]

        for x, y, contents in question_positions:
            self.add_question_block(x, y, contents)

        # Monedas en patrones
        for i in range(20):
            self.add_coin(1000 + i * 35, 240)

        # Enemigos - más Goombas en subterráneo
        enemy_positions = [
            (400, 520),
            (650, 310),
            (950, 260),
            (1350, 360),
            (1750, 310),
            (2150, 260),
            (2550, 360),
            (2950, 310),
            (3350, 260),
            (3750, 360),
            (4150, 310),
        ]

        for x, y in enemy_positions:
            self.add_goomba(x, y)


class World1_3(Level):
    """Mundo 1-3 - Nivel aéreo con plataformas"""

    def __init__(self):
        super().__init__(5500)
        self.background_color = LIGHT_BLUE
        self.build()

    def build(self):
        """Construir nivel 1-3 (aéreo)"""
        # Suelo inicial y final solamente
        self.add_ground(0, 560, 400)
        self.add_ground(5100, 560, 400)

        # Plataformas flotantes en patrón ascendente/descendente
        platform_pattern = [
            (400, 500, 120),
            (600, 450, 120),
            (800, 400, 120),
            (1000, 350, 120),
            (1200, 300, 160),  # Pico
            (1400, 350, 120),
            (1600, 400, 120),
            (1800, 450, 120),
            (2000, 400, 120),
            (2200, 350, 120),
            (2400, 300, 160),
            (2600, 250, 120),  # Muy alto
            (2800, 300, 120),
            (3000, 350, 120),
            (3200, 400, 160),
            (3400, 350, 120),
            (3600, 300, 120),
            (3800, 350, 120),
            (4000, 400, 120),
            (4200, 450, 120),
            (4400, 500, 160),
            (4650, 520, 200),
            (4950, 540, 150),
        ]

        for x, y, width in platform_pattern:
            self.add_platform(x, y, width)

        # Bloques y monedas en el aire
        for i in range(15):
            x = 500 + i * 300
            self.add_question_block(x, 200, ITEM_COIN)

            # Monedas alrededor
            for j in range(3):
                self.add_coin(x - 40 + j * 40, 160)

        # Power-ups estratégicos
        self.add_question_block(1220, 240, ITEM_FIRE_FLOWER)
        self.add_question_block(2620, 190, ITEM_STAR)
        self.add_question_block(4220, 390, ITEM_1UP)

        # Koopas en plataformas (más desafiante en el aire)
        koopa_platforms = [
            (1050, 310),
            (1650, 360),
            (2450, 260),
            (3050, 310),
            (3650, 260),
            (4250, 410),
        ]

        for x, y in koopa_platforms:
            self.add_koopa(x, y, "red")

        # Goombas adicionales
        goomba_positions = [
            (150, 520),
            (750, 360),
            (1450, 310),
            (2150, 310),
            (2850, 260),
            (3450, 310),
            (4050, 360),
            (4750, 480),
        ]

        for x, y in goomba_positions:
            self.add_goomba(x, y)

        # Nubes decorativas (más que en otros niveles)
        for i in range(20):
            cloud = Cloud(i * 300 + 50, 50 + (i % 3) * 30)
            self.decorations.add(cloud)


class Cloud(pygame.sprite.Sprite):
    """Nube decorativa"""

    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((80, 40), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.draw()

    def draw(self):
        """Dibujar nube"""
        # Tres círculos para formar la nube
        pygame.draw.circle(self.image, WHITE, (20, 25), 15)
        pygame.draw.circle(self.image, WHITE, (40, 20), 18)
        pygame.draw.circle(self.image, WHITE, (60, 25), 15)
        # Rellenar el medio
        pygame.draw.rect(self.image, WHITE, (20, 20, 40, 15))


class Bush(pygame.sprite.Sprite):
    """Arbusto decorativo"""

    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((60, 24), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.draw()

    def draw(self):
        """Dibujar arbusto"""
        # Tres semicírculos para formar el arbusto
        pygame.draw.circle(self.image, DARK_GREEN, (15, 16), 12)
        pygame.draw.circle(self.image, DARK_GREEN, (30, 12), 14)
        pygame.draw.circle(self.image, DARK_GREEN, (45, 16), 12)
        # Base
        pygame.draw.rect(self.image, DARK_GREEN, (10, 16, 40, 8))
