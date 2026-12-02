# Conclusiones, riesgos y acciones prioritarias

## Diez conclusiones de mayor impacto

1. **El rendimiento se diseña antes del go-live.** Establecer baseline en PoC y repetir en FAT, SAT, UAT y después de cambios relevantes.
2. **No medir una red que aún no responde trazados funcionalmente.** Definir área y alcance QA/QC, depurar errores de topología y validar subredes representativas.
3. **El tamaño de la red no es número de filas GIS.** Terminales, rutas, segmentos, asociaciones y objetos no espaciales multiplican los elementos procesados.
4. **Partir de Essentials/Lean cuando satisface los requisitos.** Justificar tiers, atributos y funcionalidad extra; comparar antes de desplegar.
5. **El tiempo total no diagnostica la causa.** Analizar los pasos del log, los elementos recorridos y las operaciones de actualización/DBMS.
6. **Trace no equivale al conjunto mostrado al usuario.** Un Isolation Trace puede recorrer una subred completa y devolver pocas entidades.
7. **Dirty Area no es sinónimo de Error.** Las verificaciones de consistencia tienen costo, pero desactivarlas no corrige los datos.
8. **Update Subnetwork no es una sola escritura.** Incluye traza, actualización, reset, Subnetwork Line, tablas y diagramas conforme a configuración.
9. **Subredes y exportación deben responder al negocio.** Alternativas (Connected/Digitized Direction Trace, JSON y scripts) cubren solo ciertos requisitos.
10. **Sin trazabilidad no hay optimización reproducible.** Guardar modelo, versión, prueba, parámetros, fecha y logs; reportar P95 y outliers.

## Compromisos recomendados

| Plazo sugerido | Acción | Entregable | Responsable sugerido |
|---|---|---|---|
| 1 semana | Crear matriz de requisitos y operaciones críticas | Lista priorizada de workflows | Arquitectura + negocio |
| 2 semanas | Definir protocolo, dataset y KPI | Plan de pruebas aceptado | QA / Arquitectura |
| 3 semanas | Ejecutar baseline A/B Lean vs Expanded | Reporte con log y resultados | Especialista UN |
| 4 semanas | Revisar cuellos de botella por paso | Hipótesis y plan correctivo | GIS/DBA/Infraestructura |
| Antes de producción | Ejecutar SAT, validar límites y cerrar riesgos | Evidencias y criterios de aceptación | Equipo de proyecto |

Los plazos son **propuesta de adopción**, no compromisos hechos por los organizadores.

## Tres takeaways para compartir

- *Performance must be designed early and verified with reproducible baselines.*
- *Every additional network element, attribute or association should justify its business value.*
- *Diagnose the exact operation and its internal steps before changing infrastructure or configuration.*
