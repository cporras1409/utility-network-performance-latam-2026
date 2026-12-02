# Guía práctica de diagnóstico por síntoma

| Síntoma | Aislar primero | Evidencia | Comprobación de interpretación |
|---|---|---|---|
| Trace lento | tipo Trace, tier, controladores, barreras, categorías, propagación | TraceLog, traversed/returned, tiempos de pasos | Una respuesta de 1 entidad puede recorrer miles |
| Validate lento | volumen de cambios, número de elementos, atributos y reglas | build logs, alcance de validación, Dirty Areas | Diferenciar Enable inicial de Validate parcial |
| Update Subnetwork lento | Trace interno vs populate/reset vs Subnetwork Line/diagram | ambos logs, número de entidades modificadas | Diferenciar Initial/No-op/Partial/Full/Reset |
| Export Subnetwork lento | Result Types, asociaciones, atributos y JSON | log, bytes exportados, subred Clean | Un archivo grande no demuestra Trace lento |
| Enterprise lento, local normal | servicio, DBMS, concurrencia, red y arquitectura | ArcGIS Server/DB logs, requests, plan SQL | No adjudicar automáticamente a Utility Network |
| Aumento tras despliegue | cambios de esquema, configuraciones y versión | change log, build A/B, reportes de esquema | Los cambios pueden no ser reversibles tras publicar |

## Procedimiento

1. **Definir operación exacta y resultado esperado**; no aceptar solo «Utility Network está lenta».
2. **Confirmar condición funcional**: errores, Dirty Areas, subred Clean/Dirty/Invalid y datos presentes.
3. **Aislar**: repetir con datos controlados/locales cuando aplique; registrar diferencias con Enterprise.
4. **Capturar logs por ventana corta**, no dejar Verbose/Debug indefinidamente.
5. **Separar pasos** del proceso y confirmar si resultado, entidades, geometría o JSON varían.
6. **Repetir ≥ 3 veces** bajo condiciones iguales (cantidad recomendada para el plan, no requisito del evento); documentar caché y concurrencia.
7. **Contrastar una sola variable** del modelo/configuración y verificar funcionalidad resultante.
8. **Comunicar** tiempo central, P95, peor caso, causa confirmada vs hipótesis y acciones siguientes.

No modificar directamente tablas internas de UN ni eliminar historial versionado para «resolver» síntomas sin un procedimiento soportado y un respaldo.
