# 🍄 Super Mario Bros - PyGame Edition

¡Un juego completo de Super Mario Bros creado en Python con Pygame!

## 📋 Características

### 🎮 Jugabilidad Completa
- **Mario con 3 estados**: Pequeño, Grande, Fuego
- **Sistema de vidas y puntuación**
- **Power-ups**: Super Mushroom, Fire Flower, Super Star, 1-Up
- **Monedas coleccionables**
- **Sistema de tiempo por nivel**

### 👾 Enemigos Variados
- **Goomba**: Hongo marrón básico
- **Koopa Troopa**: Tortuga que se puede usar como proyectil
- **Piranha Plant**: Planta que sale de tuberías
- **Bullet Bill**: Balas disparadas desde cañones
- **Bill Blaster**: Cañones que disparan Bullet Bills

### 🏗️ Niveles Diseñados
- **World 1-1**: Nivel clásico de inicio con tuberías y enemigos
- **World 1-2**: Nivel subterráneo con más plataformas
- **World 1-3**: Nivel aéreo con plataformas flotantes

### ✨ Efectos Visuales
- **Sistema de partículas** para explosiones y efectos
- **Animaciones detalladas** de personajes
- **Cámara con scrolling suave**
- **HUD completo** con estadísticas
- **Menús y pantallas** de transición

## 🎯 Controles

| Tecla | Acción |
|-------|--------|
| ← → | Mover a Mario |
| ↓ | Agacharse (cuando es grande) |
| SPACE | Saltar |
| SHIFT | Correr (sprint) |
| CTRL | Disparar bola de fuego (con Fire Flower) |
| P | Pausar |
| ESC | Menú / Salir |
| R | Reiniciar (en Game Over) |

## 📁 Estructura del Proyecto

```
Mario/
├── main.py              # Loop principal del juego
├── config.py            # Configuración y constantes
├── entities/            # Personajes y objetos
│   ├── __init__.py
│   ├── player.py        # Mario y Fireball
│   ├── enemies.py       # Todos los enemigos
│   └── items.py         # Power-ups, bloques, monedas
├── levels/              # Sistema de niveles
│   ├── __init__.py
│   └── level_manager.py # Mundos 1-1, 1-2, 1-3
├── utils/               # Utilidades
│   ├── __init__.py
│   ├── camera.py        # Cámara con scrolling
│   ├── hud.py           # Interfaz de usuario
│   └── particles.py     # Sistema de partículas
└── assets/              # Recursos (vacío por ahora)
```

## 🚀 Instalación y Ejecución

### Requisitos
- Python 3.7 o superior
- Pygame

### Instalación

1. **Instala Pygame:**
```bash
pip install pygame
```

2. **Ejecuta el juego:**
```bash
python main.py
```

## 🎨 Características Técnicas

### Diseño Modular
- **Separación de responsabilidades** en módulos
- **Clases bien definidas** para cada entidad
- **Sistema de configuración centralizado**
- **Fácil de extender y modificar**

### Física del Juego
- **Gravedad realista**
- **Colisiones precisas**
- **Saltos con control variable**
- **Fricción en el suelo**

### Sistema de Power-ups
- **Transformaciones de Mario** (pequeño → grande → fuego)
- **Invencibilidad temporal** al recibir daño
- **Estrella** para invencibilidad total
- **Sistema de vidas** con 1-Up mushrooms

### Enemigos Inteligentes
- **Patrullas automáticas**
- **Diferentes comportamientos** por tipo
- **Interacción con el entorno**
- **Animaciones únicas**

## 🏆 Sistema de Puntuación

| Acción | Puntos |
|--------|--------|
| Moneda | 100 |
| Pisar enemigo | 100 |
| Super Mushroom | 1000 |
| Fire Flower | 1000 |
| Super Star | 1000 |
| Bonus de tiempo | 50 × segundos restantes |

## 🎭 Paleta de Colores

El juego usa colores fieles al Mario original:
- **Mario**: Rojo (#E40058), Azul (#0058F8), Piel (#FFDCB1)
- **Goomba**: Marrón oscuro
- **Koopa**: Verde/Rojo según variante
- **Monedas**: Dorado con efecto 3D
- **Bloques**: Naranja para preguntas, marrón para ladrillos

## 🔧 Personalización

### Modificar Configuración
Edita `config.py` para cambiar:
- Velocidad del jugador
- Poder de salto
- Tiempo de nivel
- Número de vidas iniciales
- Valores de puntuación

### Crear Nuevos Niveles
1. Abre `levels/level_manager.py`
2. Crea una nueva clase heredando de `Level`
3. Define el diseño en el método `build()`
4. Agrega el nivel a la lista en `main.py`

### Añadir Nuevos Enemigos
1. Crea una clase en `entities/enemies.py` heredando de `Enemy`
2. Define su comportamiento en `update()`
3. Dibuja su apariencia en `draw()`

## 🐛 Solución de Problemas

### El juego va lento
- Reduce el número de partículas en `config.py`
- Disminuye el tamaño de los niveles

### Los controles no responden
- Asegúrate de que Pygame esté instalado correctamente
- Verifica que no hay otros programas capturando el teclado

### Error de importación
- Verifica que todos los archivos `__init__.py` existen
- Asegúrate de ejecutar desde la carpeta raíz del proyecto

## 🎓 Aprendizaje

Este proyecto es excelente para aprender:
- **Programación orientada a objetos**
- **Desarrollo de videojuegos**
- **Manejo de sprites y colisiones**
- **Sistemas de partículas**
- **Arquitectura modular**

## 📝 Licencia

Este es un proyecto educativo creado con fines de aprendizaje.
Super Mario Bros es una marca registrada de Nintendo.

## 🌟 Créditos

- **Diseño Original**: Nintendo
- **Implementación**: PyGame Edition
- **Motor**: Pygame

## 🚧 Futuras Mejoras

- [ ] Más niveles y mundos
- [ ] Música y efectos de sonido
- [ ] Modo multijugador
- [ ] Jefes finales
- [ ] Sistema de guardado
- [ ] Sprites personalizados
- [ ] Más power-ups
- [ ] Modo difícil

---

¡Disfruta jugando! 🎮🍄⭐
