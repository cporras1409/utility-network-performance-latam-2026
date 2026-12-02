# Memoria técnica detallada — Assessing Utility Network Performance, LATAM 2026

**Fechas:** 11 y 12 de noviembre de 2026  
**Naturaleza:** Apuntes técnicos de capacitación; no constituyen una especificación oficial de producto ni un informe de pruebas ejecutadas sobre un cliente.  
**Fuentes:** diapositivas compartidas en la conversación y transcripciones de Zoom. Las transcripciones de cada fecha son mayormente capturas acumulativas: se privilegia la más extensa del **11 de noviembre (14:25:51)** y la más extensa del **12 de noviembre (14:10:59)**, conservando las otras como respaldo.  
**Criterio de lectura:** `[Exposición]` = explicación de la sesión; `[Interpretación]` = consecuencia técnica derivada; `[Acción]` = propuesta para proyectos. Los ejemplos mostrados en la presentación no deben confundirse con una medición reproducible en un entorno del cliente.

---

## Resumen ejecutivo

El mensaje transversal de las dos jornadas es que **el rendimiento se diseña desde el inicio, se mide durante la prueba de concepto y se verifica antes de salir a producción**. No se debe esperar a encontrar operaciones lentas en producción para descubrir el costo de una decisión de modelado. La evaluación debe separar los efectos del **modelo de red** de los de la **arquitectura Enterprise** y establecer una línea base con procedimientos repetibles.

Las cuatro operaciones centrales tratadas fueron **Enable / Validate Network Topology, Trace, Update Subnetwork y Export Subnetwork**. Cada una tiene un propósito funcional distinto, consume recursos de manera diferente y requiere escenarios de prueba propios. Los resultados visibles para el usuario (por ejemplo, las entidades retornadas por un Trace) no equivalen al trabajo interno ejecutado por el motor topológico. Un modelo que tiene pocas filas GIS puede generar millones de elementos internos mediante terminales, rutas, segmentos y asociaciones.

Las recomendaciones principales son: iniciar con un **Asset Package mínimo viable**; justificar el uso de atributos de red, asociaciones, terminales, tiers y subredes; depurar los errores topológicos antes de medir; automatizar la captura y el análisis de registros; reportar percentiles y casos atípicos, no solo promedios; y vincular cada resultado con su configuración y su log original.

## 1. Objetivos, alcance y criterio de éxito

### 1.1 Preguntas que orientaron el evento

1. ¿Qué configuraciones de Utility Network afectan el rendimiento y cómo estimar su riesgo antes de comprometer recursos?
2. ¿Cómo medir ese costo con precisión, reconociendo las limitaciones de cada metodología?
3. ¿Cómo incorporar las pruebas a cada fase del proyecto y convertirlas en criterios verificables de aceptación?
4. ¿Qué alternativas de modelado o de flujo de trabajo resuelven requisitos con menos complejidad?

### 1.2 Fuera del alcance principal

No se profundizó en migración específica de datos, técnicas generales de modelado GIS, Telecom Domain Network, attribute rules, branch versioning como disciplina independiente, administración completa de ArcGIS Enterprise, publicación de servicios ni aplicaciones web/móviles. Algunos de esos asuntos se mencionaron solamente cuando afectan la medición de las cuatro operaciones.

### 1.3 Qué se entiende por un buen resultado

No basta con que una operación sea rápida: **debe ser correcta**, medible, representativa y repetible. Una referencia válida requiere un área de datos libre de errores topológicos relevantes, subredes funcionales cuando la prueba dependa de ellas, configuración conocida, una ventana de prueba, y conservación de resultados comparables a través de iteraciones de migración, FAT, SAT y UAT.

---

# Jornada 1 — 11 de noviembre: fundamentos, medición, diagnóstico y construcción de topología

## 2. Baselines y aseguramiento de calidad

**[Exposición]** Las pruebas unitarias deben realizarse desde el comienzo del proyecto. La PoC es el momento apropiado para establecer una primera línea base; posteriormente, se repiten al finalizar cada iteración de migración o una decisión relevante del modelo. Se deben conservar juntos los resultados y el registro de cambios.

La secuencia propuesta en la presentación es **desplegar Asset Package → resolver errores topológicos → construir subredes trazables → medir el rendimiento**. Los resultados solo son comparables si se documentan el alcance físico, los componentes del esquema, las funciones evaluadas y las limitaciones del conjunto de datos. En proyectos muy grandes puede justificarse delimitar el área de prueba, pero esa limitación debe figurar claramente en el informe.

**[Acción]** Para cada caso de prueba registrar: identificador; versión de ArcGIS Pro/Enterprise/UN; dominio y tier; volumen de entidades y elementos; equipo/infraestructura; configuración y archivo de entrada; operación; resultado funcional esperado; tiempo total; tiempos internos; errores; logs asociados; responsable y fecha.

## 3. Monitoreo pasivo, activo y aislamiento del entorno

**Monitoreo pasivo:** ArcGIS Monitor para capas de arquitectura, planes y estadísticas de ejecución de consultas del DBMS, y Create Schema Report para inspeccionar el modelo. **Monitoreo activo:** ArcGIS Server Logs, Diagnostic Monitor de ArcGIS Pro, Fiddler/JMeter, trazas de SDE/DBMS y Compare Schema.

**[Exposición]** Los registros de **ArcGIS Pro Diagnostic Monitor** describen operaciones del cliente: no sustituyen los logs del servidor cuando las operaciones se ejecutan por servicios Enterprise. Se guardan bajo `Documents/ArcGIS/Diagnostics` y pueden contener operación, duración y mensajes de detalle. El registro puede generar archivos muy grandes si permanece activo; los niveles Debug/Verbose deben utilizarse cuidadosamente, especialmente en producción.

Una **Mobile Geodatabase** permite aislar el comportamiento de Utility Network de varios factores de la arquitectura Enterprise: es útil para estudiar cambios de configuración y hardware. La comparación local/Enterprise ayuda a formular hipótesis, pero las pruebas locales **no sustituyen** FAT y SAT sobre el despliegue real.

**Ejemplo oral compartido:** un Update Subnetwork reportado alrededor de siete minutos en un entorno de cliente se contrastó con una ejecución local cercana a 11 segundos. Las diferencias en el número y tipo de entidades procesadas y en la reproducción del procedimiento mostraron que no era válido atribuir automáticamente la demora al DBMS. El caso se utilizó para enseñar a localizar pasos específicos en los logs, no para establecer una causa raíz universal.

## 4. Medición, KPI y analítica de logs

**Operaciones a evaluar:** Trace, Validate Network Topology, Update Subnetwork y, de ser requerido, Export Subnetwork. Es importante distinguir un *Enable* inicial de una validación pequeña, o un Update Subnetwork inicial de un ajuste recurrente. Las subredes pequeñas y grandes representan condiciones diferentes.

**Indicadores recomendados:** tiempo total, media, mínimo, máximo, **P95**, tamaño de subred, elementos recorridos, entidades retornadas, entidades actualizadas, tiempos por paso, consumo y tamaño de resultados. Las métricas deben segmentarse por tier, tipo de Trace, flujo de trabajo y configuración.

**[Exposición]** Un ejemplo de Trace mostró **0,454 s**, **10.910 entidades recorridas**, **1 entidad retornada** y un paso `Include Associations` cercano a **0,100 s**. Se trata de una ilustración del valor de descomponer el tiempo por pasos; no es un SLA para otras redes. También se presentó una tabla A/B con tiempos menores bajo una configuración B, pero sin las condiciones suficientes para inferir la causa de la diferencia.

Los gráficos de dispersión (tiempo frente a tamaño de la subred), distribuciones, valores atípicos y enlaces al log original pueden revelar costos fijos, crecimiento con la escala y anomalías que el promedio oculta. **No descartar outliers sin investigarlos.**

**[Acción]** Automatizar la ejecución, captura de logs, procesamiento, cálculo de KPI y reportes. Los artefactos deben guardarse por `CasoPrueba-FechaHora`, con scripts, parámetros JSON/XML, logs, resultados estructurados, reportes y versiones de datos. Vaciar o aislar los directorios de captura antes de cada prueba.

## 5. Foundations, Asset Package y costo de conveniencia

**[Exposición]** Muchas Foundations tienen variantes **Essentials** y **Expanded**. Se recomienda evaluar primero Essentials, aplicar solo la configuración necesaria mediante el flujo de copia de red y comparar con Expanded cuando los requisitos del cliente lo justifiquen. En casos donde el modelo del cliente se parece más a Expanded, partir de este último puede tener sentido, pero exige depuración.

`D_Configurations` permite **withholding**: excluir configuraciones del despliegue sin eliminarlas físicamente del Asset Package original. No equivale a poder volver a incorporar libremente esos elementos a una Utility Network ya desplegada. Evitar eliminar manualmente campos requeridos por network attributes o configuraciones relacionadas.

**Minimum Viable Product:** excluir subtipos, campos y configuraciones no utilizados, medir costo/beneficio y documentar el impacto sobre migración y mantenimiento. La presentación ofrece un ejemplo oral de mayor consumo relativo de memoria en un modelo Expanded; no fija una proporción universal aplicable a cualquier foundation.

`D_Rename` permite administrar renombrados y terminología, inclusive variantes de traducción. Una configuración de renombrado se aplica por ejecución. **Alias** y descripciones de valores codificados pueden adaptar la presentación sin alterar innecesariamente el esquema físico.

**[Acción]** Elaborar un inventario de dependencias entre atributos, reglas, terminales, categorías, controladores, definiciones de subred y aplicaciones antes de retirar componentes.

## 6. Network Topology: de las features al grafo de conectividad

**[Exposición]** La validación procesa datos y configuración GIS para generar o actualizar una representación topológica usada por los análisis. Los trazados se apoyan en esta representación, que contiene **junction elements, edge elements, connectivity, terminal paths, asociaciones y network weights**. Se presentó conceptualmente como un grafo y como un índice de conectividad; esta última es una analogía, no el nombre oficial de la estructura.

Una **feature no equivale necesariamente a un único network element**. Un dispositivo con dos terminales y un camino válido puede contribuir tres elementos; una línea puede descomponerse en varios segmentos cuando existen conexiones internas; los objetos Edge requieren junctions de origen y destino y pueden apoyarse en System Junctions. El número de vértices de una línea no es por sí solo el número de elementos topológicos.

El modelado detallado con objetos no espaciales, terminales y asociaciones puede multiplicar la cantidad de elementos internos. El material analiza el riesgo de rutas directas entre terminales que dejan atravesar un dispositivo sin respetar las unidades no espaciales internas. En **ese modelo específico**, configurar la ruta directa como `None` puede evitar un bypass indeseado; no es una regla general para todos los dispositivos.

La herramienta **Feature Properties** fue presentada como recurso avanzado para inspeccionar elementos, terminales y conectividad de la topología mediante escenarios soportados de acceso directo/local; no debe suponerse que muestra lo mismo a través de cualquier Feature Service.

## 7. Dirty Areas, network attributes y operaciones de Enable/Disable

**Dirty Area ≠ Topology Error.** Una Dirty Area puede representar una edición pendiente de validar; solo algunas expresan un error concreto. El `Status` es una máscara de bits con valores: 0 topología deshabilitada; 1 feature insertada/modificada; 2 eliminada; 4 asociación modificada; 8 error de feature; 16 error de objeto; 32 error de subred. Un valor compuesto identifica varias condiciones (p. ej. 9 = 1 + 8). `Error Code` identifica tipos de error cuando proceda.

**[Exposición]** En presencia de cambios sin validar, la topología puede conservar información anterior. Por ello un Trace puede responder según un estado previo de un interruptor. Antes de interpretar una prueba de rendimiento se debe evaluar la consistencia del área y de la subred.

**Network attributes:** se diferencian atributos del sistema y del usuario. Los **in-line** tienen capacidad limitada pero acceso más rápido; los **out-of-line** admiten más posibilidades de almacenamiento, con costo de acceso adicional. La exposición recomienda privilegiar in-line para atributos utilizados repetidamente por definiciones de subred y trazados de alta frecuencia, y retirar atributos de red no requeridos **siempre que** no tengan dependencias funcionales.

**Disable Network Topology** elimina la conectividad almacenada y deja información derivada (subredes, subnetwork lines y diagramas) pendiente de reconstrucción/actualización. Las tablas del sistema participan del versionamiento; el esquema no se trata como una edición versionada. La sesión recomendó especial cuidado con las versiones y procesos Reconcile. Se mencionaron flujos alternativos para algunos cambios de esquema en ArcGIS Pro 3.8 y posteriores; **las capacidades exactas dependen de herramienta y versión, y deben verificarse antes de ejecutarlas**.

---

# Jornada 2 — 12 de noviembre: Trace, Update y Export Subnetwork

## 8. Trace: propósito, recorridos y resultados

La sesión inició con tres temas: **Trace, Update Subnetwork y Export Subnetwork**. El instructor caracterizó Trace como un análisis configurado sobre la conectividad para resolver necesidades como aislamiento, upstream/downstream, búsqueda de protección, control de calidad y generación de JSON de integración.

**[Exposición, transcripción 07:12–07:24]** Un Trace necesita un punto de partida (elemento, feature o subnetwork name), condiciones de detención (barreras explícitas o condicionales) y, opcionalmente, filtros de resultado. Los controladores aportan la referencia de flujo en trazados basados en subredes; las terminales restringen el paso pero **no crean por sí mismas la dirección del flujo**. Un Trace de aislamiento puede recorrer una zona de presión completa para descubrir controladores y luego mostrar solo la zona aislada. Por eso **traversed elements** y **returned elements** deben medirse separadamente. <Fuente: transcripción del 12 de noviembre, 07:12–07:24.>

Los **Connectivity Traces** o los trazados por **digitized direction** permiten ciertos análisis sin subredes configuradas. La exposición advierte que un aislamiento aproximado basado en válvulas, pero sin las fuentes de presión, no equivale a un verdadero aislamiento operacional.

## 9. Trace Configurations, barreras y terminal paths

Condition barriers, filter barriers, functions, propagation y result types añaden evaluaciones al recorrido y pueden elevar su costo. Las **Network Categories** pueden reemplazar varias comparaciones repetitivas de asset types cuando modelan correctamente la misma condición. Se recomienda utilizar **Named Trace Configurations** para operaciones habituales y mantenerlas consistentes entre clientes de escritorio, web y móviles.

Una ruta entre terminales se materializa como un elemento de red. Se mostraron variantes como **All, None, Up-to-Down y Mutually Exclusive**; su elección afecta conectividad, barreras, propagación y resultados. Cambiar la ruta efectiva requiere validar la topología. La condición de barrera se evalúa cuando el recorrido atraviesa la ruta pertinente; cambiar el estado de un dispositivo no modifica necesariamente otras líneas unidas al mismo terminal.

## 10. Calidad de subredes y Validate Consistency

Los errores de nombres de subred inconsistentes pueden aparecer cuando un Trace descubre varios controladores con nombres incompatibles. Causas habituales: conexiones indebidas entre subredes, estados erróneos de dispositivos y terminales mal asignadas. Una estrategia de QA/QC es rastrear hasta las barreras/controladores y verificar el diseño con referencias conocidas.

`Validate Consistency` puede comprobar Dirty Areas relacionadas con el recorrido. **Tiene un costo de rendimiento**, particularmente cuando la red mantiene cantidades considerables de registros o historia de estabilización. La recomendación expuesta fue desactivar esta comprobación **temporalmente en pruebas de estabilización controladas**, activándola una vez los datos estén depurados; no debe presentarse como solución a los errores. Las versiones antiguas pueden conservar ediciones que reintroduzcan condiciones incompatibles al reconciliar/publicar.

Pruebas de Trace: medir **resultado devuelto, elementos recorridos y tiempo**, y variar atributos, categorías, barreras, funciones, propagación, tipos de resultado y consistencia. Incluir al menos **Subnetwork Trace**, **Isolation Trace** y, cuando corresponda, **Digitized Direction Trace**.

## 11. Update Subnetwork: trabajo interno

**[Exposición]** `Update Subnetwork` utiliza trazados para determinar conectividad y pertenencia; actualiza o restablece nombres de subred y valores propagados, modifica la tabla Subnetworks, Subnetwork Line y diagramas del sistema según la definición; además administra información relacionada con controladores deshabilitados.

Se debe separar el tiempo del **Trace inicial** de la escritura efectiva de atributos, el **reset de información** (por ejemplo, `IsConnected=False` y `SubnetworkName=Unknown` para elementos que salen de la subred), y la generación de diagramas. El material indica que el restablecimiento puede resultar más costoso que completar valores. Las concatenaciones de nombres de subred pueden provocar consultas complejas.

La comparación **With Events / Without Events** fue un énfasis: With Events permite generar registros de edición e historia bajo el flujo versionado, mientras Without Events evita cierta generación de eventos e historia, pero tiene restricciones sobre las filas que puede modificar dentro de una versión. Se mostraron diferencias tanto para DEFAULT como para versiones de trabajo. No debe seleccionarse el modo solo por velocidad: hay implicaciones de trazabilidad y corrección funcional.

**Estados de subred:** Clean al actualizar satisfactoriamente, Dirty cuando cambios/validaciones requieren refrescar información, e Invalid tras actualización fallida. `Manage Is Dirty` influye en cómo se administran estados entre versiones y DEFAULT. El costo y la cadencia de Update Subnetwork se deben definir en función de los tiers requeridos y del ciclo de Reconcile/Post.

**Partitioned vs. Hierarchical:** en Partitioned una feature pertenece a una subred; en Hierarchical puede pertenecer a una por tier. Considerar si se necesitan Subnetwork Lines y estado administrado en todos los tiers. **Overlap Detection** asociado con propagación puede examinar subredes vecinas, aumentando significativamente los elementos recorridos si hay límites deficientes o errores de topología.

## 12. ¿Es necesario administrar subredes para todo?

**[Exposición]** Las subredes son necesarias para los trazados específicamente basados en subredes, pero no toda necesidad de conectividad requiere administrar cada ramificación como una subred. En aguas residuales y pluviales puede emplearse dirección digitalizada; para ciertos análisis parciales puede servir un Connectivity Trace; la baja tensión con muchísimas subredes puede justificar analizar un flujo por trazado y scripting que mantenga atributos. Estas opciones **no sustituyen automáticamente** todas las funciones, garantías ni salidas de `Update Subnetwork`.

**[Interpretación]** Decidir según criterios funcionales: qué deben consumir OMS/ADMS u otros sistemas, si se necesitan controladores y jerarquías, requisitos de calidad, número de subredes, frecuencia de actualización y carga sobre la infraestructura.

## 13. Plan de pruebas para Update Subnetwork

| Escenario | Qué reproduce | Precaución |
|---|---|---|
| Initial Update | Primera actualización tras despliegue | No utilizarla como única baseline; puede tener optimizaciones específicas |
| No-op | Actualización sin cambios efectivos | Define escenario de costo bajo, no cero |
| Partial Op | Actualización o reset de un subconjunto razonable | Requiere preparar cambios representativos de conectividad |
| Full Update | Completar atributos de una subred completa después de un reset | Diferente de la primera actualización |
| Full Reset | Retirar nombres/propagaciones conforme a caso de laboratorio | Ejecutar solo en entorno de prueba preparado |

La presentación y las explicaciones orales mencionan optimizaciones asociadas a ArcGIS Pro 3.7 / Enterprise 12.1 para ciertas condiciones iniciales; la disponibilidad exacta requiere revisión de versión/parches antes de comprometerla con clientes.

**Métricas:** `Trace Log` (tiempo, elementos, tamaño), `Update Subnetwork Log` (entidades modificadas, reset, tiempo de escritura), tiempo de diagramas y evidencia de versionamiento/historial. Evaluar Default vs. Version, With vs. Without Events, políticas de inclusión de contenido, asociaciones y propagación.

## 14. Export Subnetwork: integración y costo de salida

`Export Subnetwork` recorre la subred y genera un resultado estructurado con conectividad, entidades, atributos, asociaciones y, opcionalmente, geometrías, valores propagados y datos relacionados. Se usa para integraciones con sistemas como OMS y análisis de ingeniería. La presentación diferencia el **último Update Subnetwork** del **último export reconocido**; el segundo puede alimentar flujos de reconocimiento/limpieza según la configuración y el ciclo de estado.

La exportación requiere las condiciones de estado/consistencia que exija el procedimiento presentado (subred Clean en el escenario del material). Para ciertos requerimientos de integración con subred Dirty puede evaluarse un Trace que produzca JSON; no es un reemplazo funcional completo.

**Minimización de payload:** seleccionar estrictamente los Result Types necesarios; si se necesitan conectividad y features, incluir geometría en features solo cuando el consumidor la requiera; excluir atributos redundantes, descripciones de depuración y datos relacionados no solicitados. Los archivos pueden crecer a varios gigabytes y todo el contenido debe serializarse/deserializarse al pasar por servicios.

**Tres tipos de atributos:**

- **Network attributes in-line:** almacenamiento limitado (en la exposición, entero), acceso rápido; adecuados para uso repetido en Trace y definiciones de subred.
- **Out-of-line:** mayor flexibilidad de datos/almacenamiento, con mayor costo potencial; evaluar para cálculos menos frecuentes o exportación.
- **Non-network attributes:** no intervienen como pesos de red para Trace/Update, pero pueden recuperarse desde las features en la salida JSON, incluidos registros relacionados. **Si un atributo solo se usa para exportar, no convertirlo automáticamente en network attribute**.

La metodología recomendada es definir primero los campos requeridos por el consumidor y comparar exportaciones con distintos Result Types y configuraciones, observando tamaño de archivo, tiempo de Trace, serialización, transferencia y procesamiento del lado receptor.

## 15. Secuencia integrada del laboratorio

La diapositiva de revisión presenta esta secuencia de referencia:

1. Enable Network Topology.
2. Update Subnetwork — Initial Update.
3. Trace Subnetwork.
4. Export Subnetwork.
5. Mark Subnetworks Dirty.
6. Update Subnetwork — No Op.
7. Disable Network Topology.
8. Enable Network Topology.
9. Update Subnetwork — Reset.
10. Mark Subnetworks Dirty.
11. Update Subnetwork — Full Update.

**[Advertencia]** Es un flujo didáctico para un laboratorio controlado, **no un procedimiento para ejecutar secuencialmente sobre producción**.

---

# Síntesis transversal y decisiones de arquitectura

## 16. Matriz de factores de rendimiento

| Factor | Operaciones afectadas | Evidencia / acción |
|---|---|---|
| Número de network elements frente a features | Validate, Trace, Update | Contar/inspeccionar elementos, terminales y asociaciones |
| Asset Package Expanded y configuraciones sobrantes | Enable, Validate y memoria | Comparar modelo mínimo con modelo amplio |
| Network Attributes in-line/out-of-line | Trace, Update, Validate | Inventario de dependencias y pruebas A/B |
| Barreras, filtros, propagación, funciones | Trace y operaciones que lo invocan | Descomponer pasos del log |
| Dirty Areas y errores topológicos | Validate, Trace y calidad de resultados | Depurar, distinguir edición pendiente de error |
| Estado y número de subredes | Update, Export | Definir tiers y política de actualización necesaria |
| Edit Mode e historia branch versioned | Update | Probar DEFAULT/versión y With/Without Events |
| Diagramas de sistema | Update | Medir con/sin generación conforme al requisito |
| Result Types y atributos exportados | Export, transferencia | Minimizar JSON y medir tamaño/serialización |
| Servicios, DBMS e infraestructura | Todas en Enterprise | Medir por capa y comparar con entorno local |

## 17. Metodología propuesta para proyectos

**Fase preventa/descubrimiento.** Definir casos de uso, volumen esperado de datos y usuarios, operaciones críticas y objetivos de tiempo. Identificar requisitos que justifican cada tier, subred, terminal, asociación y atributo de red. Acordar cómo se medirán los tiempos y el percentil de aceptación.

**Fase diseño/PoC.** Crear modelo mínimo viable con un área topológicamente coherente; ejecutar las cuatro operaciones pertinentes; guardar baseline. Preparar comparación Essentials/Expanded o variantes de configuración e identificar costos funcionales y de rendimiento.

**Fase migración.** Repetir los mismos casos tras iteraciones de carga y cambios de esquema, con change log. Registrar errores y Dirty Areas, controlar tamaño de subred y cantidad de elementos internos.

**Fase FAT/SAT/UAT.** Ejecutar el conjunto en Enterprise real; incorporar concurrencia representativa, operación versionada, carga de servicios, tiempos de DBMS y tráfico cliente. Investigar P95, máximos y outliers. Validar funcionalidad además de tiempo.

**Previo a go-live.** Verificar datos, versiones de estabilización, controladores, nombres, consistencia, política de actualización de subredes y exportación, monitoreo y umbrales. Conservar una baseline firmada y el inventario de limitaciones.

## 18. Conclusiones técnicas prioritarias

1. **La performance es una decisión de diseño:** la configuración y la estructura topológica importan tanto como CPU, RAM, DBMS o red.
2. **No comparar pruebas distintas:** toda medición requiere la misma operación, tamaño, configuración, versión y metodología para ser interpretable.
3. **La calidad precede al rendimiento:** la existencia de Dirty Areas no implica siempre un error; la inconsistencia no validada sí compromete la confianza en resultados y comparaciones.
4. **Features no son Network Elements:** terminales, segmentación y asociaciones explican por qué el costo de una red puede superar lo previsto a partir del número de registros.
5. **Un Trace pequeño puede recorrer una red grande:** medir `traversed` y `returned` por separado.
6. **Cada cálculo tiene costo:** limitar filtros, funciones, propagación y atributos a los requisitos del caso de uso.
7. **Update Subnetwork es más que un Trace:** incluye escritura, reset, historial, estado, líneas y diagramas.
8. **Las subredes no son la única respuesta:** analizar alternativas cuando el negocio solo necesita conectividad o atribución parcial.
9. **Export Subnetwork debe ser minimalista:** los Result Types determinan el costo de generar y mover grandes JSON.
10. **Diagnóstico = evidencia:** conservar el log original, el entorno y el cambio de configuración que llevó a cada resultado.

## 19. Tres takeaways y compromiso para compartir

**Takeaway 1:** Diseñar con un modelo de Utility Network mínimo y justificable; agregar detalle solo cuando exista un beneficio funcional probado.

**Takeaway 2:** Establecer una baseline de rendimiento desde la PoC y repetirla en migración, FAT, SAT y antes de producción, con métricas reproducibles.

**Takeaway 3:** Distinguir operaciones internas y carga de infraestructura para diagnosticar sin confundir un problema de modelo con uno de servicios o DBMS.

**Compromiso en inglés para compartir:** *“My commitment is to bring performance testing into the early stages of our Utility Network projects, establish measurable baselines, evaluate the impact of data-model decisions, and share these practices with our teams and customers before go-live.”*

## 20. Recursos citados durante el evento

- **Helpful Utility Network Links Dashboard** (QR mostrado en la diapositiva de conclusión; destino no verificado en estas notas).
- **Utility Network Diagnostics** y **Parsing Utility Network Diagnostic Logs**.
- *ArcGIS Utility Network: Updating and Exporting Subnetwork Scalability Analysis* — Dev Summit 2026.
- *Assessing Utility Network Performance* — IMGIS 2026.
- Artículos mencionados en las diapositivas: *Understanding Subnetworks: Events*, *Understanding Subnetworks: Status*, *Utility Network and Network Attributes*, *Removing configuration from a Utility Network Foundation*, *Renaming items in an asset package*, *Modeling related data in a utility network*, *Electrical phasing and propagation*.

## 21. Temas que requieren verificación antes de recomendar implementación

- Compatibilidad exacta de optimizaciones anunciadas para Pro 3.7 / Enterprise 12.1 y necesidad de parches.
- Operaciones de cambio de esquema permitidas sin deshabilitar la topología según herramienta y versión.
- Restricciones exactas de Edit Mode With/Without Events en DEFAULT y versiones y su efecto sobre la historia.
- Escenarios concretos donde Update/Export eliminan registros de controladores o subredes deshabilitados.
- Estructura exacta y codificación de atributos in-line/out-of-line en la versión desplegada.
- Destino de los QR y enlaces complementarios.

---

## Anexo A. Evidencia y límites de esta versión

- Se analizaron los **materiales visuales compartidos durante la conversación** y las transcripciones TXT disponibles en el entorno.
- Las transcripciones de Zoom están repetidas en capturas acumulativas con horarios de cierre distintos. **No representan sesiones adicionales**.
- Captura extensa del **11-nov-2026:** `Caio Victer's Zoom Meeting transcript_2026-11-11_14.25.51.txt` (termina mientras explica Dirty Areas).  
- Captura extensa del **12-nov-2026:** `Caio Victer's Zoom Meeting transcript_2026-11-12_14.10.59.txt` (termina en el cierre de recursos y preguntas).  
- Los nombres de los hablantes que aparecen en subtítulos automáticos pueden incluir errores de asignación; las ideas se atribuyen a “la exposición/el instructor” salvo identificación suficientemente segura.
- Estas notas organizan el contenido y agregan recomendaciones explícitamente marcadas. No incluyen capturas originales incrustadas ni constituyen la versión maquetada en la plantilla Word corporativa.
