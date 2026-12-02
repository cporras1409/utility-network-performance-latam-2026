# Matriz de articulación: conocimiento → taller → validación

| Tema del evento | Guía / ejercicio | Pregunta de investigación | Evidencia necesaria | Decisión que permite tomar |
|---|---|---|---|---|
| Monitoring & Diagnostic Logs | LAB-A / E01 | ¿Qué paso del Trace consume tiempo? | TraceLog, paso, duración, elementos | Distinguir cálculo de comunicación/servicio |
| Baseline reproducible | LAB-A / E02 | ¿Cuál es la referencia del modelo Expanded? | tiempos de Trace, Enable, Disable, Update inicial y No-op | Establecer referencia antes de modificar esquema |
| Foundations & D_Configurations | LAB-A / E03 | ¿Qué componentes no apoyan requisitos? | lista de exclusiones y configuración guardada | Construir modelo Lean |
| Cost of Convenience | LAB-A / E04 | ¿Cómo cambia el rendimiento entre modelos? | mismos casos, caché fría/caliente, log original | Justificar o rechazar complejidad |
| Analytics & KPI | LAB-B / E05 | ¿Qué se ve al descomponer logs y graficar? | logs XML, métricas por paso, histogramas/dispersión | Explicar outliers y crecimiento |
| Network Topology & Dirty Areas | LAB-B / E06 | ¿Qué cuesta reconstruir la topología? | Build logs y condiciones de estado | Depurar modelo y atributos necesarios |
| Trace, terminales, filtros | LAB-B / E07 | ¿Qué configuración amplía el recorrido? | traversed vs returned; condiciones | Optimizar criterios sin romper semántica |
| Update Subnetwork | LAB-B / E08 | ¿Cuánto cuesta Trace vs Update/Reset? | TraceLog + UpdateSubnetworkLog | Escoger modo de edición, escenarios y frecuencia |
| Export Subnetwork | LAB-B / E09 | ¿Qué contenidos determinan tamaño y tiempo? | Export log, JSON, tamaño, Result Types | Ajustar integración OMS/ingeniería |

## Consecuencia de arquitectura

Cada modificación del modelo o de la configuración debe tener: **hipótesis**, **línea base**, **comparación A/B**, **criterio de aceptación**, **resultado funcional** y **registro de cambios**. Si no son iguales los datos, el escenario, el estado topológico y las condiciones de caché, no se puede concluir causalidad a partir del tiempo total.
