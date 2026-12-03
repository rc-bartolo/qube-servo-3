---
layout: default
permalink: /index.html
title: Informe de balanceo
nav_order: 1
---

# Balanceo de un péndulo de Furuta mediante Double DQN

**Universidad Iberoamericana · Control Inteligente · Equipo 4 · Otoño 2026**  
**Unidad experimental:** Péndulo 1, Quanser QUBE-Servo 3. **Integrantes:** Bartolo, Leo y Emilio.

## Resumen

El motor sólo actúa sobre el brazo horizontal. Para sostener el péndulo vertical debe desplazar ese brazo a tiempo y conservar recorrido para la siguiente corrección. Entrenamos una misma red en dos etapas. Llamamos agente 1 a la versión de los primeros 1000 episodios y agente 2 a la que obtuvimos al continuar el entrenamiento hasta el episodio 2000. Cada 10 ms nuestra red elige uno de nueve voltajes. En una respuesta simulada de 10 s, el péndulo regresa cerca de 0° después del transitorio y el brazo conserva un desplazamiento cercano a −7°. En el laboratorio sostuvimos la varilla cerca de la vertical y la soltamos. Grabamos un intervalo de balanceo antes de que el péndulo cayera.

**Palabras clave:** aprendizaje por refuerzo profundo, control de balanceo, péndulo rotatorio, Simulink, QUARC.

[Informe en formato IEEE (PDF)](assets/files/informe.pdf) · [Código del equipo en GitHub](https://github.com/LeoGonYama39/deep_QLearningParaPenduloFuruta)
