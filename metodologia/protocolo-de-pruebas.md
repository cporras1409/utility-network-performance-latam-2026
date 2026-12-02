# Protocolo de medición y comparación

## 1. Definir la prueba

Identificador, propósito de negocio, operación exacta, dataset, subred/tier, configuración UN, software, máquina/CPU/RAM, entorno (local/Enterprise), tipo de caché, concurrencia y unidad de duración.

## 2. Verificar calidad

Antes de medir, anotar errores topológicos, Dirty Areas, estado Clean/Dirty/Invalid y limitaciones de alcance. La existencia de Dirty Areas no equivale por sí sola a errores.

## 3. Controlar variables

Mantener estables datos, parámetros y arquitectura; modificar solo el factor A/B investigado. Registrar si Trace se ejecuta en frío o después de precalentamiento. Evitar comparar pruebas locales con Enterprise sin explicar las diferencias.

## 4. Escenarios por operación

- Trace: Subnetwork / Isolation / Digitized Direction; resultados vs recorridos; Validate Consistency ON/OFF solo cuando corresponde, sin ocultar problemas.
- Topology: Enable/Disable, Validate parcial, volumen de dirty areas y cambios de atributos.
- Update: Initial, No-op, Partial, Full Update, Full Reset. Registrar reset de nombres y diagrams.
- Export: Subnetwork Clean, Result Types, asociaciones, volumen del JSON y requisitos OMS.

## 5. Capturar e informar

Capturar logs de cliente y servidor/DB cuando corresponda; la instrumentación puede alterar la medición. Usar ventana limitada y no exponer identificadores o datos de clientes. Métricas mínimas: duración total y pasos, número de elementos recorridos, devueltos y editados (si existen), P95, media, mínimo, máximo y outliers.

## 6. Criterios de aceptación

Los KPI deben acordarse con el cliente por proceso, tier, tamaño de red y frecuencia de uso. No hay tiempos universales que garanticen conformidad. Adjuntar resumen, evidencia original, desviaciones y riesgos pendientes.
