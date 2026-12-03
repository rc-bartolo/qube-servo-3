---
layout: default
permalink: /06-equipo.html
title: Evidencia y equipo
nav_order: 6
---

<header class="section-cover">
<h1>Evidencia, equipo y referencias</h1>
<img class="qube-trio" src="assets/img/trio-qube-sombrero-maneki-gorra.svg" width="400" height="252" alt="Gatito negro con sombrero mexicano, maneki-neko blanco y gatito alto con gorra roja junto al péndulo.">
</header>

Somos Bartolo, Leo y Emilio, integrantes del Equipo 4. Trabajamos con el Péndulo 1. En nuestro repositorio conservamos el modelo de Simulink, los pesos del agente 2 y los archivos que utilizamos para llevar la política al QUBE.

| Fecha del registro | Avance | Revisión |
|---|---|---|
| 4 nov. 2026 | Incorporamos el modelo y los primeros archivos de entrenamiento. | 118ea2e, 9f00e36 |
| 14 nov. 2026 | Integramos el modelo para evaluar el controlador en la planta. | 1f3f8aa |
| 18 nov. 2026 | Actualizamos los scripts y organizamos los archivos del proyecto. | 4583dc9, 12fc449 |

## Archivos del proyecto


- [Modelo no lineal](https://github.com/LeoGonYama39/deep_QLearningParaPenduloFuruta/blob/12fc449a542a238cdea9a58ca7f912b1ff9bbae5/PenduloQUBE.slx)
- [Agente 2 · versión final](https://github.com/LeoGonYama39/deep_QLearningParaPenduloFuruta/blob/12fc449a542a238cdea9a58ca7f912b1ff9bbae5/checkpoints_dqn/intento2/agente2.mat)
- [Modelo físico](https://github.com/LeoGonYama39/deep_QLearningParaPenduloFuruta/blob/12fc449a542a238cdea9a58ca7f912b1ff9bbae5/ParaEvaluar/pruebaReal_DQN.slx)
- [Supervisor discreto](https://github.com/LeoGonYama39/deep_QLearningParaPenduloFuruta/blob/12fc449a542a238cdea9a58ca7f912b1ff9bbae5/ParaEvaluar/dqn_qube_rt.m)
- [Inferencia numérica](https://github.com/LeoGonYama39/deep_QLearningParaPenduloFuruta/blob/12fc449a542a238cdea9a58ca7f912b1ff9bbae5/ParaEvaluar/dqn_policy.m)
- [Primera exportación de pesos](https://github.com/LeoGonYama39/deep_QLearningParaPenduloFuruta/blob/12fc449a542a238cdea9a58ca7f912b1ff9bbae5/ParaEvaluar/DQN_pesos.mat)
- [Comparación numérica de la exportación](https://github.com/LeoGonYama39/deep_QLearningParaPenduloFuruta/blob/12fc449a542a238cdea9a58ca7f912b1ff9bbae5/ParaEvaluar/DQN_verificacion.mat)

[Historial de desarrollo](https://github.com/LeoGonYama39/deep_QLearningParaPenduloFuruta/commits/main/) · [Plantilla de documentación del curso](https://github.com/HuberGiron/portafolio-just-the-docs)

**Referencia académica.** A. López González y J. A. Caballero Mora, *Proyecto Final – Control Inteligente*, 29 de octubre de 2026, secs. 1, 2 y 4, Universidad Iberoamericana.
