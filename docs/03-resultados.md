---
layout: default
permalink: /03-resultados.html
title: III. Resultados
nav_order: 4
---

# III. Análisis de resultados

## Aprendizaje en tres etapas

![Monitor del primer agente, episodios 1 a 1000](assets/img/fase1.png)

**Fig. 3. Episodios 1–1000.** La recompensa es inicialmente negativa y presenta caídas profundas alrededor de los episodios 200–300. Después sube y se mantiene cerca de 400 en buena parte de la segunda mitad. El último episodio registra 425.0 y el promedio móvil 420.7. Las dos capturas compartidas del monitor del 4 de noviembre muestran la misma sesión.

![Monitor del segundo agente, primera continuación](assets/img/fase2.png)

**Fig. 4. Episodios 1001–2000.** El monitor reinicia su contador horizontal al comenzar la sesión. Se observa una caída pronunciada durante el primer centenar local y recuperación posterior. El último episodio registra 417.7 y el promedio móvil 397.0. Las notas del equipo relacionan esta etapa con velocidades iniciales y ruido de voltaje.

![Monitor de la tercera etapa recuperado del repositorio del equipo](assets/img/fase3.jpg)

**Fig. 5. Episodios 2001–3000.** La curva publicada en el repositorio muestra retornos altos interrumpidos por episodios negativos. El promedio móvil final es aproximadamente 340.2. Las tres sesiones cambian las condiciones de entrenamiento. Comparar sus promedios finales por sí solos no identifica qué política tolera mejor la misma perturbación. La curva Episode Q0 representa la estimación del valor inicial del episodio y se interpreta por separado del retorno observado.

## Respuesta temporal en simulación

![Ángulos del péndulo y del brazo y voltaje del agente durante diez segundos](assets/img/simulacion.png)

**Fig. 6. Comprobación del agente.** En la captura del equipo, α oscila primero a ambos lados de la vertical y permanece cerca de 0° después del transitorio. El brazo se desplaza aproximadamente de +25° a −22° y termina alrededor de −7°. El voltaje presenta correcciones grandes al inicio y pulsos pequeños en régimen. Los valores son lecturas visuales. Un tiempo de establecimiento defendible exige fijar la banda y calcular cuánto tiempo permanece dentro de ella.

El script evaluar.m de la revisión final selecciona agente3.mat y usa un inicio aleatorio. La imagen compartida por sí sola no identifica qué checkpoint ni qué condiciones iniciales la produjeron.

## Demostración física

<div style="aspect-ratio:16/9;max-width:860px"><iframe title="Demostración de balanceo en el QUBE-Servo 3" src="https://www.youtube-nocookie.com/embed/SMdmXQPtpqU" style="width:100%;height:100%;border:0" loading="lazy" allowfullscreen></iframe></div>

[Reproducir la demostración en YouTube](https://www.youtube.com/watch?v=SMdmXQPtpqU)

![Preparación manual de la varilla al inicio](assets/img/video-0.jpg)
![Varilla próxima a la vertical con las manos retiradas a los nueve segundos](assets/img/video-9.jpg)
![Una mano delante del péndulo en el segundo dieciocho](assets/img/video-18.jpg)
![Péndulo inclinado en el segundo veintisiete](assets/img/video-27.jpg)

**Fig. 7. Secuencia de laboratorio.** Las vistas previas del propio video corresponden aproximadamente a 0, 9, 18 y 27 s, en ese orden. Al inicio se sostiene el conjunto con las manos. A los 9 s se observa la varilla próxima a la vertical sin sujeción visible. A los 18 s una mano cruza el campo visual; a los 27 s la varilla aparece inclinada. El clip documenta el comportamiento del equipo, pero la imagen no identifica el estado de ARMAR, el voltaje ni la causa de la caída.

La verificación numérica incluida en ParaEvaluar/DQN_verificacion.mat compara la política exportada con su agente de origen en 265 estados. Registra cero cambios de acción y un error máximo en Q de 4.67 × 10⁻⁵. En Git, el archivo de origen Agente_Pausado_20261104_160552.mat y agente1.mat tienen contenido idéntico. Esto identifica la exportación archivada. Para identificar la red del video falta el registro de esa sesión.

**Figura experimental por integrar.** Graficar θ, α y Vₘ contra un mismo reloj, con marcas de liberación y fin del balanceo. Indicar si el voltaje corresponde a la orden del agente o a la señal posterior a la ganancia −1.

## Comparación controlada con LQR en simulación

Se realizó un ensayo complementario en Python a partir de las ecuaciones de PenduloQUBE.slx y los pesos publicados en ParaEvaluar/DQN_pesos.mat. Ambas políticas parten de θ = +4°, α = −5° y velocidades nulas. Se simulan 10 s con Runge–Kutta de cuarto orden a 1 ms, medición cuantizada a 2048 cuentas por vuelta, velocidades filtradas y decisiones a 10 ms. El ensayo inicia con el control habilitado, sin retardo de armado. Se aplican los límites de paro de 15° para el péndulo y 90° para el brazo. El voltaje se expresa en la convención del modelo.

Como referencia se diseñó un LQR discreto para la linealización en la vertical, con retención de orden cero, Q = diag(4, 10, 0.05, 0.1) y R = 0.02. La ley u = −Kx usa K ≈ [−7.464, 63.292, −3.206, 4.731]. El mando del LQR es continuo en amplitud y se satura a ±8 V. La DQN usa sus nueve niveles. El modelo qs3_lqr_ctrl.slx del equipo queda enlazado como antecedente; las métricas de la tabla proceden del ensayo complementario.

| Política | Duración | RMS de α | θ medio, último segundo | RMS de Vₘ |
|---|---:|---:|---:|---:|
| DQN | 10 s | 0.692° | −4.411° | 1.191 V |
| LQR | 10 s | 0.694° | +0.054° | 1.294 V |

![Comparación nominal de ángulo de péndulo, ángulo del brazo y acción de las dos políticas](assets/files/comparacion.png)

**Fig. 8.** Ante el mismo inicio, ambas políticas sostienen la vertical durante los 10 s con errores angulares RMS muy próximos. El LQR centra mejor el brazo y la DQN emplea menor voltaje RMS. Estos resultados corresponden a una condición inicial. En particular, los −4.411° de este ensayo y los aproximadamente −7° de la figura 6 proceden de corridas distintas.

[Script de reproducción](assets/files/ensayo_balance.py) · [Datos DQN](assets/files/DQN.csv) · [Datos LQR](assets/files/LQR.csv) · [Pesos utilizados](assets/files/DQN_pesos.mat)
