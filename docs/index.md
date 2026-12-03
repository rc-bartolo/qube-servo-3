---
layout: default
permalink: /index.html
title: Informe de balanceo
nav_order: 1
---

<header class="qube-cover">
  <p class="cover-meta">Universidad Iberoamericana · Control Inteligente · Otoño 2026</p>
  <div class="cover-grid">
    <h1>Balanceo de un péndulo de Furuta mediante Double DQN</h1>
    <img class="qube-trio" src="assets/img/trio-qube-sombrero-maneki-gorra.svg" width="400" height="252" alt="Gatito negro con sombrero mexicano, maneki-neko blanco y gatito alto con gorra roja junto al péndulo.">
  </div>
  <p class="credits"><strong>Equipo 4</strong> · Bartolo, Leo y Emilio<br>Quanser QUBE-Servo 3 · Péndulo 1</p>
</header>

## Resumen

El motor sólo actúa sobre el brazo horizontal. Para sostener el péndulo vertical debe desplazar ese brazo a tiempo y conservar recorrido para la siguiente corrección. Entrenamos una misma red en dos etapas. Llamamos agente 1 a la versión de los primeros 1000 episodios y agente 2 a la que obtuvimos al continuar el entrenamiento hasta el episodio 2000. Cada 10 ms nuestra red elige uno de nueve voltajes. En una respuesta simulada de 10 s, el péndulo regresa cerca de 0° después del transitorio y el brazo conserva un desplazamiento cercano a −7°. En el laboratorio sostuvimos la varilla cerca de la vertical y la soltamos. Grabamos un intervalo de balanceo antes de que el péndulo cayera.

**Palabras clave:** aprendizaje por refuerzo profundo, control de balanceo, péndulo rotatorio, Simulink, QUARC.

[Informe en formato IEEE (PDF)](assets/files/informe.pdf) · [Código del equipo en GitHub](https://github.com/LeoGonYama39/deep_QLearningParaPenduloFuruta)
