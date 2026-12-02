---
layout: default
permalink: /01-implementacion.html
title: I. Implementación
nav_order: 2
---

# I. Descripción de la implementación

## Modelo del sistema

Se implementó el modelo no lineal de la práctica en PenduloQUBE.slx. El ángulo θ mide la posición del brazo respecto al centro y α la desviación respecto a la vertical superior. El estado incluye también sus velocidades. En el equilibrio buscado las cuatro componentes valen cero. Una pequeña desviación del péndulo produce un momento gravitacional que tiende a alejarlo de la vertical.

El modelo calcula el par del motor como τ = kₘ(Vₘ − kₘθ̇)/Rₘ. A partir del par, la gravedad, el amortiguamiento y los términos centrífugos y de Coriolis, resuelve un sistema de dos ecuaciones acopladas para las aceleraciones. La matriz de inercia depende de α. Dos integraciones recuperan las posiciones. Las inercias nominales se calculan como Jᵣ = mᵣLᵣ²/12 y Jₚ = mₚLₚ²/12. El modelo satura internamente a ±12 V y la política de balanceo seleccionada pide como máximo ±8 V.

| Parámetro nominal en PenduloQUBE | Valor |
|---|---:|
| Resistencia de armadura | 8.4 Ω |
| Constante de par | 0.042 N·m/A |
| Masa y longitud del brazo | 0.095 kg y 0.085 m |
| Masa y longitud del péndulo | 0.024 kg y 0.129 m |
| Amortiguamiento viscoso del brazo | 0.0015 N·m·s/rad |
| Amortiguamiento viscoso del péndulo | 0.0005 N·m·s/rad |
| Gravedad | 9.81 m/s² |

## De las cuentas del encoder al voltaje

![Conversión de cuentas de los dos encoders a ángulos](assets/img/encoders.png)

**Fig. 1.** La conversión tiene una magnitud de 2π/2048 rad por cuenta. El brazo y el péndulo usan convenciones de signo distintas. El bloque inferior ajusta la referencia para que α sea cero arriba. En laboratorio se comprobaron esa referencia y el cero del brazo centrado.

El filtro de entrenamiento es s/(0.005s + 1). Para ejecutarlo en un lazo discreto a 1 ms, el controlador usa la aproximación de Tustin: v[k] = (9/11)v[k−1] + (2000/11)Δp[k]. Para el péndulo se envuelve el incremento angular antes de filtrar, lo que evita derivar un salto artificial de una vuelta. Cada diez lecturas se actualiza el mando. Esta separación conserva el intervalo de decisión usado en entrenamiento y permite comprobar los límites entre decisiones.

![Modelo físico de Simulink con ARMAR, ControlDQN y las señales de adquisición](assets/img/control.png)

**Fig. 2.** El modelo físico conecta el módulo QAL con ControlDQN y lleva la orden al motor mediante una ganancia −1. La salida nuevaAccion identifica cada decisión; dos decisiones consecutivas pueden elegir el mismo voltaje.

La ejecución en Monitor & Tune usa el objetivo quarc_win64.tlc. La conversión de la política a operaciones matriciales permitió compilar el modelo después de que el bloque RL Agent presentara un error de generación de código. dqn_policy.m incorpora los pesos durante la compilación. En la versión archivada, el armado exige un flanco de ARMAR, al menos 100 lecturas, |α| ≤ 5°, |θ| ≤ 15° y ambas velocidades ≤ 1 rad/s en magnitud. Durante el control se dispara el paro si |α| ≥ 15°, |θ| ≥ 90° o aparece falloHW. La salida enclavada es 0 V.

**Validación dinámica pendiente.** La práctica pide simular la misma entrada registrada en planta. Para cerrar esta prueba se requieren Vₘ(t), θ(t), α(t), condición inicial y punto del esquema donde se midió el voltaje. Con esas señales se podrán superponer las respuestas y comparar por eje el transitorio y el error RMS.
