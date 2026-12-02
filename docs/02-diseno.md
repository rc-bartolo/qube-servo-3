---
layout: default
permalink: /02-diseno.html
title: II. Diseño del agente
nav_order: 3
---

# II. Diseño del agente

**Observación y acción.** El agente observa [θ, α, θ̇, α̇] en radianes y rad/s. Una misma inclinación puede exigir acciones distintas según el péndulo se acerque a la vertical o se aleje de ella. Cada 10 ms se selecciona un voltaje de {−8, −4, −1.5, −0.3, 0, 0.3, 1.5, 4, 8} V. La mayor resolución cerca de cero permite correcciones pequeñas.

**Recompensa.** En un paso válido, r = 1 − 10α² − 4θ² − 0.1α̇² − 0.05θ̇² − 0.02Vₘ². Un retardo unitario en la rama de voltaje hacia la recompensa evita el lazo algebraico. Cuando |α| > 15° o |θ| > 90° en entrenamiento, termina el episodio con recompensa −100. Las penalizaciones acumuladas antes del paro explican por qué un episodio puede sumar mucho menos que −100.

**Política.** Una red de cuatro entradas, dos capas densas de 128 neuronas con ReLU y nueve salidas estima un valor Q por voltaje. En evaluación se toma el mayor Q. En entrenamiento se explora con una política ε-greedy y se reutilizan transiciones mediante memoria de experiencias. Double DQN elige la acción siguiente con la red en línea y la evalúa con la red objetivo.

| Ajuste | Configuración documentada |
|---|---|
| Entrenamiento inicial | γ = 0.99, tasa de aprendizaje 0.001, gradiente limitado a 1 |
| Memoria y red objetivo | 100 000 transiciones, lotes de 128, copia completa cada 200 actualizaciones |
| Exploración inicial | ε = 1, mínimo 0.02, decaimiento 0.0001 |
| Episodio | 5 s, hasta 500 decisiones; promedio móvil de 20 episodios |
| Afinación desde agente2.mat | Tasa 0.0002; ε = 0.08, mínimo 0.01 y decaimiento 0.00001; meta de recompensa media 485 |

**Por qué cambió el diseño.** En las notas del primer intento, el péndulo podía alcanzar la vertical mientras el motor quedaba lejos del centro. El equipo aumentó de 1 a 4 el peso de θ, de 0.005 a 0.02 el costo de voltaje y redujo la acción extrema de 10 a 8 V. Al modificar varios factores juntos, la diferencia observada describe el efecto conjunto.

**Qué cambió al reentrenar.** El script histórico inicializa α en ±5° y θ en ±15°. La versión final reanuda agente2.mat con α en ±10° y θ en ±30°. Además varía θ̇ hasta ±150°/s. En la mitad de los reinicios, α̇ apunta hacia el centro con magnitud entre 30 y 130°/s; en los demás se muestrea entre −60 y +60°/s. Así se ensayan liberaciones con movimiento residual. Las notas también registran ruido de voltaje en la segunda etapa; su amplitud queda por identificar para reproducir esa sesión.
