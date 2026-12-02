---
layout: default
permalink: /index.html
title: Informe de balanceo
nav_order: 1
---

# Balanceo de un péndulo de Furuta mediante Double DQN

**Universidad Iberoamericana · Control Inteligente · Equipo 4 · Otoño 2026**  
**Unidad experimental:** Péndulo 1, Quanser QUBE-Servo 3. **Equipo consignado:** Bartolo, Leo y Emilio.

## Resumen

El motor sólo actúa sobre el brazo horizontal. Para sostener el péndulo vertical debe desplazar ese brazo a tiempo y conservar recorrido para la siguiente corrección. Estudiamos este compromiso entrenando en simulación una red que cada 10 ms elige uno de nueve voltajes. En una respuesta simulada de 10 s, el péndulo regresa cerca de 0° después del transitorio y el brazo conserva un desplazamiento cercano a −7°. El video de laboratorio documenta un intervalo de balanceo físico y una pérdida posterior de la vertical. Las imágenes permiten distinguir esas etapas; para cuantificar el error físico se requieren los encoders sincronizados con el mando.

**Palabras clave:** aprendizaje por refuerzo profundo, control de balanceo, péndulo rotatorio, Simulink, QUARC.

[Informe en formato IEEE (PDF)](assets/files/informe.pdf) · [Código del equipo en GitHub](https://github.com/LeoGonYama39/deep_QLearningParaPenduloFuruta)

## Lectura del informe

La implementación describe qué mide y qué controla el equipo. El diseño explica qué aprendió la red. Los resultados conectan las curvas de entrenamiento con la respuesta simulada y el video. Las últimas dos secciones delimitan la evaluación de robustez y las conclusiones que admite la evidencia.
