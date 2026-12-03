---
layout: default
permalink: /02-diseno.html
title: II. Diseño del agente
nav_order: 3
---

# II. Diseño del agente

**Observación y acción.** El agente observa [θ, α, θ̇, α̇] en radianes y rad/s. Una misma inclinación puede exigir acciones distintas según el péndulo se acerque a la vertical o se aleje de ella. Cada 10 ms nuestra política elige un voltaje de {−8, −4, −1.5, −0.3, 0, 0.3, 1.5, 4, 8} V. La mayor resolución cerca de cero permite correcciones pequeñas.

**Recompensa.** En un paso válido, r = 1 − 10α² − 4θ² − 0.1α̇² − 0.05θ̇² − 0.02Vₘ². Un retardo unitario en la rama de voltaje hacia la recompensa evita el lazo algebraico. Cuando |α| > 15° o |θ| > 90° en entrenamiento, termina el episodio con recompensa −100. Las penalizaciones acumuladas antes del paro explican por qué un episodio puede sumar mucho menos que −100.

**Política.** Una red de cuatro entradas, dos capas densas de 128 neuronas con ReLU y nueve salidas estima un valor Q por voltaje. Durante el entrenamiento exploramos con una política ε-greedy y reutilizamos transiciones guardadas en memoria. Al evaluar, elegimos el voltaje con el mayor Q. Double DQN elige la acción siguiente con la red en línea y la evalúa con la red objetivo.

| Ajuste | Configuración documentada |
|---|---|
| Entrenamiento inicial | γ = 0.99, tasa de aprendizaje 0.001, gradiente limitado a 1 |
| Memoria y red objetivo | 100 000 transiciones, lotes de 128, copia completa cada 200 actualizaciones |
| Exploración inicial | ε = 1, mínimo 0.02, decaimiento 0.0001 |
| Episodio | 5 s, hasta 500 decisiones; promedio móvil de 20 episodios |

**Ajustes de diseño.** En las primeras pruebas logramos mantener la varilla arriba mientras el brazo quedaba desplazado. Para acercarlo al centro, aumentamos de 1 a 4 el peso de θ. También elevamos de 0.005 a 0.02 el costo del voltaje y redujimos la acción extrema de 10 a 8 V. Como cambiamos los tres ajustes juntos, interpretamos su efecto en conjunto.

**Ajuste fino (*fine-tuning*).** Cargamos los pesos del agente 1 y continuamos su entrenamiento durante 1000 episodios más. En esta segunda etapa variamos las velocidades iniciales del brazo (θ̇) y del péndulo (α̇) para representar el movimiento al soltar la varilla. También añadimos ruido al voltaje del motor (Vₘ). Guardamos la política resultante como agente 2 y la elegimos para la prueba final.
