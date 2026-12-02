---
layout: default
permalink: /04-robustez.html
title: IV. Robustez
nav_order: 5
---

# IV. Análisis de robustez

Con los pesos de la DQN congelados se repitió el ensayo nominal en 18 escenarios. Cada escenario modifica un solo valor del cuadro 2 de la práctica en −2 % o +2 %. Se incluyeron Rₘ, kₘ, mᵣ, Lᵣ, mₚ, Lₚ, Dᵣ, Dₚ y g. Las inercias se recalcularon al variar masa o longitud. La variación de g se incluyó para cubrir todo el cuadro nominal. Los 19 ensayos comparten condición inicial, observación, integrador, límites y horizonte.

![RMS angular del péndulo para cada parámetro con variaciones de menos y más dos por ciento](assets/files/robustez.png)

**Fig. 9.** El nominal produjo un RMS de α de 0.692°. Las 18 variaciones completaron los 10 s y sus RMS quedaron entre 0.708° y 0.896°. El mayor incremento se observó con Lᵣ +2 % (0.896°, aproximadamente 30 % sobre el nominal). El desplazamiento medio del brazo durante el último segundo varió aproximadamente de −8.68° a −2.74°. Un cambio pequeño en el error del péndulo puede acompañarse de un cambio apreciable en el centrado del brazo.

La simulación acredita tolerancia local en los puntos evaluados. Las combinaciones simultáneas de parámetros, otras liberaciones y la planta física quedan fuera de ese conjunto. Las columnas de la tabla descargable identifican el factor aplicado, el tiempo simulado, ambas métricas angulares, el voltaje RMS y si se completó el horizonte.

[Tabla completa de resultados](assets/files/resultados.csv) · [Código del ensayo](assets/files/ensayo_balance.py)
