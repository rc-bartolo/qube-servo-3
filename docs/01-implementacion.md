---
layout: default
permalink: /01-implementacion.html
title: I. Implementación
nav_order: 2
---

<header class="section-cover">
<h1>I. Descripción de la implementación</h1>
<img class="qube-trio" src="assets/img/trio-qube-sombrero-maneki-gorra.svg" width="400" height="252" alt="Gatito negro con sombrero mexicano, maneki-neko blanco y gatito alto con gorra roja junto al péndulo.">
</header>

## Modelo del sistema

Modelamos el brazo y el péndulo en Simulink con el archivo PenduloQUBE.slx. El ángulo θ mide la posición del brazo respecto al centro y α la desviación respecto a la vertical superior. El estado incluye también sus velocidades. En el equilibrio buscado las cuatro componentes valen cero. Una pequeña desviación del péndulo produce un momento gravitacional que tiende a alejarlo de la vertical.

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

**Fig. 1.** La conversión tiene una magnitud de 2π/2048 rad por cuenta. El brazo y el péndulo usan convenciones de signo distintas. El bloque inferior ajusta la referencia para que α sea cero arriba. Antes de habilitar el motor, levantamos el péndulo y centramos el brazo para comprobar los dos ceros.

El filtro de entrenamiento es s/(0.005s + 1). Para ejecutarlo en un lazo discreto a 1 ms, el controlador usa la aproximación de Tustin: v[k] = (9/11)v[k−1] + (2000/11)Δp[k]. Para el péndulo llevamos el incremento angular al intervalo de una vuelta antes de filtrarlo. Así evitamos que un cruce de la discontinuidad aparezca como un pico de velocidad. Actualizamos el mando cada diez lecturas. Esta separación conserva el intervalo de decisión usado en entrenamiento y permite comprobar los límites entre decisiones.

![Modelo físico de Simulink con ARMAR, ControlDQN y las señales de adquisición](assets/img/control.png)

**Fig. 2.** El modelo físico conecta el módulo QAL con ControlDQN y lleva la orden al motor mediante una ganancia −1. La salida nuevaAccion identifica cada decisión; dos decisiones consecutivas pueden elegir el mismo voltaje.

### Ejecución en tiempo real

Al compilar el modelo para *Monitor & Tune* con el objetivo `quarc_win64.tlc`, encontramos un error de generación de código en el bloque RL Agent. Lo sustituimos por la evaluación matricial de la red. La función `dqn_policy.m` incorpora los pesos durante la compilación.

**Armado.** Para habilitar el motor, el supervisor requiere un flanco de activación de `ARMAR` y al menos 100 lecturas. El péndulo debe estar a 5° o menos de la vertical y el brazo a 15° o menos del centro. La magnitud de la velocidad de cada eje debe ser de 1 rad/s o menos.

**Paro.** Durante el control, el supervisor corta el mando si el péndulo alcanza 15° de desviación, si el brazo alcanza 90° de desplazamiento o si se activa `falloHW`. Estos límites aplican en ambos sentidos. Tras el paro, el mando queda enclavado en 0 V.
