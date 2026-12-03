---
layout: default
permalink: /03-resultados.html
title: III. Resultados
nav_order: 4
---

<header class="section-cover">
<h1>III. Análisis de resultados</h1>
<img class="qube-trio" src="assets/img/trio-qube-sombrero-maneki-gorra.svg" width="400" height="252" alt="Gatito negro con sombrero mexicano, maneki-neko blanco y gatito alto con gorra roja junto al péndulo.">
</header>

## Del primer entrenamiento al agente final

![Recompensa por episodio del primer agente](assets/img/fase1.png)

**Fig. 3. Agente 1, episodios 1–1000.** Durante los primeros 300 episodios obtuvimos recompensas negativas y observamos varias caídas pronunciadas. En la segunda mitad de la sesión, el promedio móvil se mantuvo cerca de 400. Cerramos con una recompensa de 425.0 en el último episodio y un promedio de 420.7 en los últimos 20.

### Primera prueba en el QUBE · agente 1

En nuestra primera prueba sostuvimos la varilla cerca de la vertical y la soltamos. Con los pesos del episodio 1000, el péndulo permaneció arriba unos dos segundos antes de caer. Estimamos ese intervalo a partir de la grabación.

<video controls playsinline preload="metadata" aria-label="Primera prueba del agente 1 en el QUBE" style="width:100%;max-width:860px"><source src="assets/video/agente-1.mp4" type="video/mp4"></video>

[Ver el video del agente 1 (MP4)](assets/video/agente-1.mp4)

### Ajuste fino de la misma red

Retomamos los pesos de esa prueba y entrenamos otros 1000 episodios con velocidades iniciales en ambos ejes y ruido en el voltaje del motor. Así obtuvimos el agente 2.

![Recompensa por episodio del agente final](assets/img/fase2.png)

**Fig. 4. Agente 2, episodios 1001–2000.** Al reanudar el entrenamiento, el monitor volvió a contar desde el episodio 1. Con velocidades iniciales y ruido de voltaje, vimos una caída de la recompensa en el primer centenar de esta sesión y una recuperación posterior. El último episodio alcanzó 417.7 y el promedio móvil terminó en 397.0. **Esta es la versión que elegimos para el proyecto.**

## Respuesta temporal en simulación

![Posición del péndulo, posición del brazo y voltaje durante diez segundos](assets/img/simulacion.png)

**Fig. 5. Respuesta de balanceo durante 10 s.** En la gráfica superior vimos que el péndulo osciló a ambos lados de la vertical antes de mantenerse cerca de 0°. El brazo recorrió aproximadamente de +25° a −22° en el transitorio y terminó alrededor de −7°. La gráfica inferior muestra cómo el agente pasó de correcciones grandes a pulsos pequeños. Leímos estos valores directamente de las curvas.

## Prueba final en el QUBE · agente 2

<div style="aspect-ratio:16/9;max-width:860px"><iframe title="Demostración de balanceo en el QUBE-Servo 3" src="https://www.youtube-nocookie.com/embed/SMdmXQPtpqU" style="width:100%;height:100%;border:0" loading="lazy" allowfullscreen></iframe></div>

[Ver la prueba final del agente 2 en YouTube](https://www.youtube.com/watch?v=SMdmXQPtpqU)

![Preparación manual de la varilla al inicio](assets/img/video-0.jpg)
![Varilla próxima a la vertical con las manos retiradas a los nueve segundos](assets/img/video-9.jpg)
![Una mano delante del péndulo en el segundo dieciocho](assets/img/video-18.jpg)
![Péndulo inclinado en el segundo veintisiete](assets/img/video-27.jpg)

**Fig. 6. Ensayo en el QUBE-Servo 3.** Al inicio sostuvimos el péndulo cerca de la vertical. Hacia el segundo 9 ya habíamos retirado las manos y la varilla seguía arriba. En el segundo 18 una mano pasa frente al equipo y hacia el segundo 27 la varilla aparece inclinada.

**Comprobación de la exportación.** En el archivo de verificación de nuestra primera exportación comprobamos que la red y su implementación matricial eligieron el mismo voltaje en 265 estados. La diferencia máxima entre sus valores Q fue 4.67 × 10⁻⁵. Esta prueba corresponde a los pesos del primer agente.
