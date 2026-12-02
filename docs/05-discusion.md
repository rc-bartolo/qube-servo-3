---
layout: default
permalink: /05-discusion.html
title: V. Discusión
nav_order: 6
---

# V. Discusión y conclusiones

La política aprendida recupera la vertical en la comprobación simulada del equipo, aunque acepta un desplazamiento residual del brazo. La recompensa ayuda a interpretar esa solución: cada acción debe conciliar el error del péndulo, el centrado del brazo y el costo del voltaje. Una acción pequeña y discreta puede prolongar el equilibrio aun si persiste un error en θ. Las trazas permiten identificar el desplazamiento; aislar su causa requeriría comparar políticas con una sola modificación de diseño.

El LQR se deriva de una linealización alrededor del equilibrio y de costos explícitos. En la DQN, esos compromisos se comunican mediante la recompensa y se aprenden a partir de transiciones simuladas. Ambos dependen de la fidelidad del modelo y de las señales disponibles. En el sistema físico, un pequeño cambio de velocidad al retirar la mano, el signo del mando, la resolución del encoder y la fricción pueden modificar la recuperación. Son explicaciones que pueden contrastarse con registros equivalentes.

La evidencia física demuestra un intervalo de balanceo y delimita una pérdida posterior de la vertical. Las curvas de aprendizaje y las variaciones de parámetros aportan información complementaria: las primeras describen sesiones con exploración y condiciones cambiantes; las segundas evalúan la misma política en ensayos controlados. Para cerrar la comparación entre simulación y planta se necesitan las señales físicas en unidades y con marcas de tiempo.
