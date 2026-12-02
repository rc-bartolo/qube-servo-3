---
layout: default
permalink: /05-discusion.html
title: IV. Discusión
nav_order: 5
---

# IV. Discusión y conclusiones

Al entrenar el controlador buscamos mantener el péndulo arriba y devolver el brazo al centro. En la simulación conseguimos lo primero con un error residual visible en el segundo objetivo. Mientras α permanecía cerca de 0°, θ terminó alrededor de −7°. Al evaluar el balanceo, por tanto, revisamos los dos ángulos junto con el voltaje que aplicó la red.

Elegimos el agente 2 después de entrenarlo con movimiento inicial y ruido de voltaje. En el QUBE observamos que el péndulo podía mantenerse cerca de la vertical al retirar las manos, y que después podía perder el equilibrio. Para medir la duración de ese intervalo y comparar el error angular con el de Simulink, nos falta sincronizar las lecturas de los dos encoders con el mando aplicado y el estado del supervisor.
