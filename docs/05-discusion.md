---
layout: default
permalink: /05-discusion.html
title: IV. Discusión
nav_order: 5
---

<header class="section-cover">
<h1>IV. Discusión y conclusiones</h1>
<img class="qube-trio" src="assets/img/trio-qube-sombrero-maneki-gorra.svg" width="400" height="252" alt="Gatito negro con sombrero mexicano, maneki-neko blanco y gatito alto con gorra roja junto al péndulo.">
</header>

Al entrenar el controlador buscamos mantener el péndulo arriba y devolver el brazo al centro. En la simulación conseguimos lo primero con un error residual visible en el segundo objetivo. Mientras α permanecía cerca de 0°, θ terminó alrededor de −7°. Al evaluar el balanceo, por tanto, revisamos los dos ángulos junto con el voltaje que aplicó la red.

En nuestra primera prueba física, el agente 1 sostuvo el péndulo cerca de la vertical durante unos dos segundos después de soltarlo. Al continuar el entrenamiento, expusimos a la misma red a liberaciones con movimiento y a variaciones del voltaje. En la prueba final con el agente 2 observamos un intervalo de balanceo más largo. Esta comparación describe los dos ensayos que grabamos.
