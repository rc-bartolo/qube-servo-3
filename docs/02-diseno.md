---
layout: default
permalink: /02-diseno.html
title: II. Diseño del agente
nav_order: 3
---

<header class="section-cover">
<h1>II. Diseño del agente</h1>
<img class="qube-trio" src="assets/img/trio-qube-sombrero-maneki-gorra.svg" width="400" height="252" alt="Gatito negro con sombrero mexicano, maneki-neko blanco y gatito alto con gorra roja junto al péndulo.">
</header>

**Observación y acción.** El agente observa [θ, α, θ̇, α̇] en radianes y rad/s. Una misma inclinación puede exigir acciones distintas según el péndulo se acerque a la vertical o se aleje de ella. Cada 10 ms nuestra política elige un voltaje de {−8, −4, −1.5, −0.3, 0, 0.3, 1.5, 4, 8} V. La mayor resolución cerca de cero permite correcciones pequeñas.

### Recompensa por paso

En cada paso válido, el agente recibe un punto de partida de 1. Restamos las penalizaciones por desviación angular, velocidad y voltaje aplicado según la expresión

*r* = 1 − 10α² − 4θ² − 0.1α̇² − 0.05θ̇² − 0.02Vₘ².

Usamos un retardo unitario en la señal de voltaje que entra al cálculo de la recompensa para evitar un lazo algebraico.

**Fin del episodio.** Si el péndulo se desvía más de 15° de la vertical o el brazo se aleja más de 90° del centro, terminamos el episodio con una recompensa de −100 en ese paso. El retorno total puede ser menor que −100 porque también incluye las penalizaciones de los pasos anteriores.

### Selección de acciones

Una red de cuatro entradas, dos capas densas de 128 neuronas con ReLU y nueve salidas estima un valor Q por voltaje. Durante el entrenamiento exploramos con una política ε-greedy y reutilizamos transiciones guardadas en memoria. Al evaluar, elegimos el voltaje con el mayor Q. Double DQN elige la acción siguiente con la red en línea y la evalúa con la red objetivo.

| Ajuste | Configuración documentada |
|---|---|
| Entrenamiento inicial | γ = 0.99, tasa de aprendizaje 0.001, gradiente limitado a 1 |
| Memoria y red objetivo | 100 000 transiciones, lotes de 128, copia completa cada 200 actualizaciones |
| Exploración inicial | ε = 1, mínimo 0.02, decaimiento 0.0001 |
| Episodio | 5 s, hasta 500 decisiones; promedio móvil de 20 episodios |

### Ajustes de diseño y etapas de entrenamiento

**Intento 1 (2000 episodios).** La recompensa asignaba un peso de 10 al error del péndulo, 1 al error del brazo y 0.005 al voltaje al cuadrado. Las acciones disponibles eran −10, −5, −2, −0.5, 0, 0.5, 2, 5 y 10 V. El péndulo alcanzaba la vertical, pero el brazo permanecía desplazado y se observaron cambios bruscos de mando.

**Intento 2 (configuración seleccionada).** El peso del error del brazo aumentó a 4 y el del voltaje a 0.02. Se conservaron los pesos de 10 para la inclinación, 0.1 para la velocidad del péndulo y 0.05 para la del brazo, así como el castigo terminal de −100. Con los nueve voltajes entre −8 y +8 V, incluidos los pasos finos de ±0.3 V, las notas registran un brazo más próximo al centro y transiciones de voltaje más suaves. La exploración inicial fue del 100 %, con un mínimo del 2 % y decaimiento de 0.0001 por paso.

**Agentes 1 y 2 dentro del intento 2.** Tras los primeros 1000 episodios se guardó el agente 1. En la planta, el pequeño impulso al retirar la mano podía desestabilizar la varilla. Para obtener el agente 2 se retomaron esos pesos y se entrenó durante 1000 episodios adicionales con velocidades iniciales en ambos ejes y ruido en el voltaje del motor. El equipo observó una mejora y eligió esta versión para la demostración final.
