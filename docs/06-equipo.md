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

El Equipo 4 desarrolló el estabilizador del Péndulo 1. Leo González dirigió el entrenamiento de la DQN y su integración en el QUBE. Emilio desarrolló la primera red de subida y Bartolo entrenó la segunda, apoyó las pruebas de laboratorio y elaboró el informe.

| Periodo de 2026 | Hito |
|---|---|
| 29 oct.–4 nov. | Definición del objetivo de balanceo, modelado en Simulink y entrenamiento inicial de 1000 episodios. |
| 10–18 nov. | Integración en QUARC y pruebas en planta. El 14 de noviembre se completaron otros 1000 episodios de ajuste fino del mismo agente. |
| 19–28 nov. | Evaluación de dos redes de subida (*swing-up*) en simulación. Ninguna logró una captura reproducible desde la posición inferior. |
| 1–2 dic. | Publicación del informe y de los videos de ambas etapas del estabilizador. |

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
