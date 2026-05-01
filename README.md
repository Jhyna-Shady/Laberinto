#  Solucionador de Laberintos con BFS, Greedy y A*



##  Descripción

Este proyecto implementa y compara distintos algoritmos de búsqueda para resolver un laberinto, encontrando un camino desde un punto inicial **A** hasta un objetivo **B**, evitando obstáculos.

Se analizan los algoritmos en términos de:

* Número de estados explorados
* Calidad de la solución (óptima o no)
* Eficiencia computacional

---

##  Algoritmos implementados

### 🔹 Búsqueda en Anchura (BFS)

* Algoritmo **no informado**
* Explora por niveles
*  Garantiza solución óptima
*  Alto costo computacional

---

### 🔹 Búsqueda Greedy

* Algoritmo **informado**
* Usa heurística (distancia Manhattan)
*  Menor exploración
*  No garantiza optimalidad

---

### 🔹 Algoritmo A*

* Combina costo real + heurística
* Función: `f(n) = g(n) + h(n)`
*  Óptimo y más eficiente que BFS
*  Balance entre rendimiento y precisión

---

##  Heurística utilizada

Se utiliza la **distancia Manhattan**:

h(n) = |x₁ - x₂| + |y₁ - y₂|

Esta estima la distancia entre un nodo y el objetivo en una grilla.

---

##  Estructura del proyecto

* `Node` → Representa cada estado del problema
* `QueueFrontier` → Implementa BFS (FIFO)
* `PriorityQueueFrontier` → Usado en Greedy y A*
* `Maze` → Lógica principal del laberinto

---

##  Cómo ejecutar

1. Clona el repositorio:

```bash
git clone https://github.com/Jhyna-Shady/Laberinto.git
cd Laberinto
```

2. Ejecuta el programa:

```bash
python Laberinto.py maze.txt
```

---

## 📊 Resultados

| Algoritmo | Estados explorados | Optimalidad |
| --------- | ------------------ | ----------- |
| BFS       | 80                 |  Sí         |
| Greedy    | 48                 |  No         |
| A*        | 63                 |  Sí         |  

---

## 🖼️ Visualización

El programa genera imágenes que muestran:

* Camino solución
* Estados explorados
* Influencia de la heurística

Archivos generados:

* `maze_bfs.png`
* `por_greedy.png`
* `por_a.png`

---

##  Conclusiones

* BFS garantiza optimalidad pero es costoso.
* Greedy es el más rápido, pero no siempre óptimo.
* A* ofrece el mejor equilibrio entre eficiencia y precisión.
* La heurística Manhattan mejora significativamente el rendimiento.

---



##  Repositorio

 https://github.com/Jhyna-Shady/Laberinto

---
