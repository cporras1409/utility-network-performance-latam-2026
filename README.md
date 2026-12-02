# Assessing Utility Network Performance — LATAM 2026

**Memoria técnica en español, índice de 9 laboratorios y metodología reproducible de pruebas.**

> Evento: 11 y 12 de noviembre de 2026. Este repositorio es una **sistematización independiente de apuntes y talleres**; no es documentación oficial de Esri, ni certifica tiempos de rendimiento para sistemas de clientes.

## Empezar aquí

1. [Memoria técnica completa](docs/00-memoria-tecnica-completa.md) — explicación integrada de las dos jornadas y sus conclusiones.
2. [Ruta de aprendizaje: 9 ejercicios](talleres/README.md) — relaciona cada práctica con los temas tratados.
3. [Mapa de fuentes y trazabilidad](docs/01-mapa-de-fuentes.md) — diferencia diapositivas, transcripciones, manuales y análisis propios.
4. [Matriz temática](docs/02-matriz-temas-ejercicios.md) — del concepto al experimento y la evidencia.
5. [Protocolo de benchmarking](metodologia/protocolo-de-pruebas.md) y [plantilla de resultados](metodologia/resultados-ejemplo.csv).
6. [Hallazgos y recomendaciones](docs/03-conclusiones-y-acciones.md) y [diagnóstico de incidentes](docs/04-guia-de-diagnostico.md).

## Organización

```text
.
├── README.md
├── docs/                        # Memoria, trazabilidad, conclusiones y diagnóstico
├── talleres/                     # 9 guías originales redactadas en español (no reproducciones)
├── metodologia/                  # Plan de pruebas, plantilla CSV y controles
├── scripts/                      # Resumen de KPI a partir de mediciones propias
├── materiales-originales/        # Inventario, acceso local y derechos de terceros
├── referencias/                  # Recursos, glosario y asuntos por verificar
└── .github/                      # Plantilla de issue
```

## Dos manuales, nueve ejercicios

| Guía del taller | Ejercicios | Contenido |
|---|---|---|
| *Assessing Utility Network Performance* — Exercise Book 1.2 | 1–4 | Diagnostic Logs, Baseline Performance, Managing Configuration, Performance Comparison |
| *Design Considerations of the Utility Network* | 5–9 | Analytics, Network Topology, Trace, Update Subnetwork, Export Subnetwork |

Los dos PDF adjuntos son **presentaciones de IMGIS 2026**, usadas como referencia conceptual relacionada; no se consideran automáticamente una copia idéntica de las intervenciones orales de LATAM. Los `.docx` son **manuales de ejercicios**. Ver [inventario](materiales-originales/INVENTARIO.md).

## Qué no se publica aquí

El material original incluye documentos, diapositivas, proyectos de ArcGIS Pro, geodatabases, mapas, Toolbox, datos de laboratorio y transcripciones. **No se han añadido por defecto al repositorio**. Guardar localmente los archivos recibidos y confirmar autorización antes de redistribuir material de terceros o conversaciones de participantes. Consulte [materiales-originales/README.md](materiales-originales/README.md).

## Entorno para ejecutar los ejercicios

- ArcGIS Pro **3.7 Standard o Advanced** según el primer manual (el segundo pide Standard o Advanced sin fijar versión en su sección de requisitos).
- Extraer *The_Practical_Utility_Network.zip* en un directorio local de trabajo, **fuera de Git**.
- Abrir `Practical Utility Network/Practical Utility Network.aprx`; utilizar los mapas `Expanded Electric` y `Lean Electric`.
- Utilizar las copias de respaldo de cada ejercicio antes de repetir las comparaciones; algunas operaciones **modifican datos y estado topológico**.
- Las herramientas `UN Diagnostics` del material son ejemplos de capacitación **no soportados como herramientas principales de ArcGIS Pro**, según el segundo manual.

## Resultados y reproducibilidad

No se incluyen tiempos de ejemplo como indicadores universales. Para reportar mediciones propias, llenar [resultados-ejemplo.csv](metodologia/resultados-ejemplo.csv) y ejecutar:

```bash
python scripts/resumir_kpi.py metodologia/resultados-ejemplo.csv
```

Se obtienen conteos, mínimos, medias, máximos y percentil 95 por operación/escenario/modelo. Añadir a cada ejecución metadatos de configuración, software, datos, entorno y log original.

## Lectura y reutilización

Los textos de síntesis y plantillas originales del repositorio se pueden adaptar **con atribución** bajo los términos de [LICENSE](LICENSE); esto **no confiere derechos sobre materiales de Esri o terceros**. Cualquier aporte debe preservar la distinción entre evidencia, interpretación y recomendación.
