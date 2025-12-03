# 🏙️ Proyecto: Ciudad Pixel Art con Ciclo Día/Noche

Este proyecto es una simulación animada de una pequeña ciudad en estilo **pixel art** que incluye un ciclo completo de **día, atardecer, noche y amanecer**. Los edificios y elementos del entorno reaccionan visualmente al cambio de hora, con ventanas que se iluminan de noche y un cielo dinámico con estrellas.

---

## 🎯 Características principales

- ✅ **Ciclo dinámico de día/noche** con 4 fases: Día → Atardecer → Noche → Amanecer
- ✅ **Cielo animado** que cambia de color gradualmente
- ✅ **Sol y luna** que se mueven en trayectoria curva
- ✅ **Estrellas** que aparecen solo de noche
- ✅ **Ventanas iluminadas** que cambian de color según la fase
- ✅ **Múltiples edificios** detallados con texturas y animaciones
- ✅ **Panel solar** con diseño pixel-art
- ✅ **Animación de bandera** en la escuela
- ✅ **Código modular** y organizado por componentes

---

## 📁 Estructura del proyecto

```
📦 proyecto-ciudad-pixel/
├── main.py              # Punto de entrada y loop principal
├── components/
│   ├── escena.py        # Cielo, sol, luna, estrellas, suelo
│   ├── escuela.py       # Edificio de la escuela con bandera animada
│   ├── casa.py          # Casa con techo, chimenea y humo
│   ├── edificio.py      # Edificio moderno con ventanas detalladas
│   ├── ventanas.py      # Lógica de color de ventanas por fase
│   └── panel.py         # Panel solar con diseño pixel-art
```

---

## 🚀 Cómo ejecutar

1. **Asegúrate de tener Python instalado** (versión 3.7 o superior).
2. **Instala Pygame** si aún no lo tienes:
   ```bash
   pip install pygame
   ```
3. **Ejecuta el archivo principal**:
   ```bash
   python main.py
   ```

---

## 🎨 Componentes visuales

### 1. **Cielo dinámico** (`escena.py`)
- Interpola entre 4 colores base según la fase del día.
- Velocidad de transición controlada por `estado['t']`.
- **Fases:**
  - `0`: Día → Atardecer
  - `1`: Atardecer → Noche
  - `2`: Noche → Amanecer
  - `3`: Amanecer → Día

### 2. **Sol y luna**
- Se mueven en un arco parabólico (`math.sin`).
- Aparecen según la fase:
  - Sol en fases 0 y 3 (día y amanecer)
  - Luna en fases 1 y 2 (atardecer y noche)

### 3. **Estrellas**
- Generadas aleatoriamente.
- Solo visibles en fases 1 y 2 (noche).

### 4. **Edificios**
- **Escuela:** Edificio grande con ventanas múltiples, letrero y bandera animada.
- **Casa:** Casa residencial con techo inclinado, chimenea y humo animado.
- **Edificio moderno:** Estructura alta con ventanas cuadriculadas.

### 5. **Ventanas inteligentes** (`ventanas.py`)
- Cambian de color según la fase:
  - **Día/Atardecer/Amanecer:** Azul claro
  - **Noche:** Amarillo cálido (simulando luz interior)

### 6. **Panel solar** (`panel.py`)
- Diseño pixel-art con líneas internas.
- Posicionado en fila sobre el suelo.

---

## ⚙️ Lógica de animación

- **`estado['t']`** incrementa en cada frame (`+= 0.5`).
- **`vel = 0.007`** controla la velocidad del ciclo día/noche.
- **Fase actual** se calcula como:  
  ```python
  fase = int(t_total) % 4
  ```
  donde `t_total = estado['t'] * vel`

- Todas las funciones de dibujo reciben `fase` para ajustar sus colores.

---

## 🎮 Controles

- **Cerrar ventana:** Click en la “X” o `Alt+F4`
- **No hay controles interactivos** (solo animación automática)

---

## 🛠️ Personalización

Puedes modificar:

- **Velocidad del ciclo:** Cambia `vel` en `main.py` y `escena.py`.
- **Colores del cielo:** Modifica las constantes en `escena.py`.
- **Cantidad de estrellas:** Ajusta `range(200)` en `escena.py`.
- **Posición de edificios:** Modifica los parámetros `x`, `y` en `main.py`.

---

## 📸 Vista previa

La ventana tiene un tamaño fijo de **1500x400 píxeles**.  
El diseño incluye:

```
[ Cielo dinámico ]
[ Escuela ] [ Casa ] [ Paneles solares ] [ Edificio moderno ]
[ Suelo pixelado ]
```

---

## 🧠 Conceptos técnicos utilizados

- **Interpolación lineal de colores** (`interp()`)
- **Uso de módulo (`%`)** para ciclos infinitos
- **Coordenadas basadas en tiempo** para movimiento natural
- **Dibujo vectorial con Pygame** (rect, polygon, circle, line)
- **Separación de responsabilidades** (cada componente en su archivo)

---

## 📌 Notas

- El proyecto es **puramente visual**, sin interacción del usuario.
- Está diseñado como **demostración artística** y educativa.
- Fácilmente extendible para agregar más edificios, vehículos o efectos atmosféricos.

---

## 👨‍💻 Autor

- Jimenez Delgado Leonardo Sebastian - 22211587
- Félix Rodríguez Esaul - 23211956
- Novelo Astorga Kain Alejandro - 22211623
- Ruvalcaba Fernández Alberto Carlos - 22211653
- Luis Felipe Garcia Plascencia - 24210766
- Navarro Jimenez Angel Ivan - 23210636