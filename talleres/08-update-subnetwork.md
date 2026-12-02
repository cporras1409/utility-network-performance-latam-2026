# Taller — Update Subnetwork Deep Dive

**Fuente de procedimiento:** LAB-B, ejercicio 8. Consultar manual original para pasos exactos y capturas.

## Propósito y contexto

El manual requiere inicialmente una geodatabase fresca de Expanded y documenta la ejecución inicial antes de las actualizaciones recurrentes.

## Conexión con la jornada LATAM

La sesión relaciona este taller con el costo de las decisiones de modelado y la necesidad de mediciones repetibles. Consultar la [memoria técnica](../docs/00-memoria-tecnica-completa.md) y la [matriz de correspondencia](../docs/02-matriz-temas-ejercicios.md).

## Evidencias a conservar

TraceLog y UpdateSubnetworkLog, entidades editadas/restablecidas y diagramas.

## Advertencia o punto de control

Comparar Initial, No-op, Partial, Full y Reset como escenarios distintos, sin manipular producción.

## Registro sugerido

- Entorno, ArcGIS Pro, fecha/hora, dataset, esquema y versión.
- Estado de topología/subred antes y después, parámetros y casos de negocio.
- Nombre de archivo `caso-fechaHora.xml`, duración, unidad, y resultado funcional.
- Observación técnica: **evidencia / hipótesis / decisión** claramente diferenciadas.

**No incluir tiempos fabricados:** ejecutar y completar los campos desde los logs reales del laboratorio.
