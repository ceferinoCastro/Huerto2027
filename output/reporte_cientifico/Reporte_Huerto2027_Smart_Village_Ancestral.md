# Huerto2027 como infraestructura para una Smart Village ancestral

Reporte técnico y científico para el desarrollo de una publicación

Fecha de corte 7 de noviembre de 2026

## 1 Resumen ejecutivo

Huerto2027 dispone de una arquitectura de software que articula observaciones ambientales, mediciones de plantas, registros de calidad del agua, campañas de cultivo y recursos de visualización educativa. Su contribución potencial es convertir el huerto escolar en una infraestructura de observación, aprendizaje y toma de decisiones situada en el territorio. La propuesta de una Smart Village ancestral amplía esta capacidad hacia un modelo en el cual las comunidades deciden qué problemas abordar, cómo interpretar los datos y qué conocimientos pueden circular.

La evidencia examinada permite describir una contribución de ingeniería y formular un estudio de caso sociotécnico. No permite concluir que se hayan producido ahorros hídricos, incrementos productivos, mejoras educativas o fortalecimiento cultural medidos. Tampoco acredita por sí misma la participación efectiva de pueblos originarios en el diseño o la gobernanza. Estas dimensiones requieren evidencia de terreno y evaluación participativa.

La ruta editorial más defendible consiste en preparar un artículo de diseño y desarrollo de una plataforma para huertos escolares interculturales, acompañado de un protocolo de evaluación. Un artículo de impacto exigirá, además, series de datos depuradas, instrumentos educativos, acuerdos comunitarios y un diseño analítico que controle diferencias entre sitios y campañas.

El término Smart Village ancestral se utiliza aquí como propuesta conceptual del proyecto: una comunidad territorial con capacidad de decidir sobre herramientas digitales, agua, cultivos y conocimientos, mediante instituciones y prácticas propias y relaciones de colaboración con la escuela y la universidad. Su adopción y denominación deben ser discutidas con las comunidades; no representan una categoría ya validada ni una identidad atribuible automáticamente a todos los participantes.

## 2 Alcance y trazabilidad de la evidencia

Se realizó una revisión documental y estática del repositorio local Huerto2027, complementada con la ejecución de su suite de pruebas y una consulta bibliográfica dirigida. La revisión cubrió el backend, las dos interfaces, scripts de mantenimiento, documentación y una ficha de divulgación del proyecto. No constituye una revisión sistemática de literatura, una auditoría exhaustiva de seguridad ni una evaluación de campo.

Se distinguen cuatro niveles de afirmaciones: implementación observable en archivos; comportamiento evaluado mediante pruebas locales; antecedentes comunicados en materiales internos; y propuestas de investigación. El historial identifica como revisión de referencia el commit ef90e31, de 9 de octubre de 2026. Los directorios output y tmp contienen materiales locales no incorporados al control de versiones en el momento de la revisión.

La ficha local Smart Village Intercultural vincula el Huerto Vivo Escolar con LabAncestral, Universidad Arturo Prat y financiamiento ANID, y menciona cinco establecimientos de Colchane, Camiña, Huara, La Tirana y Pica, con un piloto inicial en Huayquique. Se trata de antecedentes reportados en una pieza de divulgación, no de certificación independiente de instalaciones operativas. Para publicar deben corroborarse los establecimientos, fechas, responsables, proyecto financiador y número de adjudicación. La página específica del proyecto no pudo recuperarse mediante la consulta web realizada y no se utilizó para verificar despliegue.

La configuración reconoce seis localidades, incluyendo Huayquique. Configurar una localidad no demuestra que su equipamiento esté instalado, calibrado y transmitiendo. El límite de veinte plantas de la interfaz administrativa describe una capacidad de registro; no corresponde a un tamaño muestral observado.

### Fuentes internas principales

- S1. README_INSTALACION.md y frontend2/README.md: instalación, interfaces y antecedentes operativos.
- S2. backend/app/main.py y backend/app/api/routes/: composición de la API y módulos implementados.
- S3. backend/app/db/mongodb.py y backend/scripts/: persistencia, índices y migraciones.
- S4. backend/app/services/sensor_associations.py y educational_measurements.py: correspondencia entre observaciones técnicas y variables educativas.
- S5. backend/app/services/hanna_csv.py y rutas de mediciones y equipos Hanna: importación, identidad y controles de calidad.
- S6. backend/app/models/plant_measurements.py y campaigns.py: validaciones y estructura del seguimiento.
- S7. frontend/index.html, frontend/js/ y frontend2/: visualización e interfaces administrativas.
- S8. backend/tests/: pruebas automatizadas; ejecución local del 7 de noviembre de 2026.
- S9. output/pdf/Ficha_Smart_Village_Moderna.pdf y tmp/ficha-moderna/build.py: comunicación conceptual e institucional.

Las rutas son relativas a la raíz del repositorio. Para el envío editorial deben acompañarse de una versión archivada y un identificador persistente cuando la política institucional y los permisos lo permitan.

## 3 Problema científico y fundamento conceptual

El problema de investigación propuesto es cómo convertir datos heterogéneos del huerto en conocimiento útil para el aprendizaje y el cuidado territorial, preservando la autoridad de los pueblos originarios sobre sus conocimientos y prioridades. La instrumentación puede registrar condiciones físicas; su significado agrícola y social depende de prácticas, calendarios, responsabilidades y experiencias que deben documentarse con quienes las sostienen.

La iniciativa Smart Villages de la Unión Internacional de Telecomunicaciones vincula infraestructura digital, capacidades locales y servicios orientados por prioridades comunitarias [1]. Para Huerto2027, esta perspectiva permite situar a la escuela como un nodo potencial de capacidades territoriales. La existencia de un tablero escolar no basta para demostrar una transformación comunitaria: se requieren uso sostenido, responsabilidades locales, mantenimiento y decisiones verificables fuera del propio sistema.

La dimensión ancestral debe expresarse en la autoridad sobre el diseño y la interpretación, y en la continuidad de prácticas vivas. No se debe tratar a los pueblos originarios como una población homogénea, atribuir identidad por localidad ni presuponer la existencia de determinados rituales o conocimientos. La pertenencia, las formas de representación y los nombres de los pueblos participantes deben registrarse mediante autoidentificación y acuerdos con las organizaciones correspondientes.

Los principios CARE aportan una orientación centrada en beneficio colectivo, autoridad para controlar, responsabilidad y ética [2]. Los principios FAIR orientan la localización, accesibilidad bajo condiciones definidas, interoperabilidad y reutilización de los datos [3]. Ambos marcos pueden combinarse: disponer de metadatos claros no obliga a abrir testimonios, conocimientos sensibles o información de estudiantes. La Declaración de Naciones Unidas sobre los Derechos de los Pueblos Indígenas constituye una referencia internacional para abordar conocimientos y participación [4]; los procedimientos aplicables al estudio deben revisarse con las instancias éticas y comunitarias pertinentes.

### Preguntas de investigación

- P1. ¿Cómo integrar datos ambientales, calidad del agua y crecimiento vegetal con trazabilidad de fuente, sitio y campaña?
- P2. ¿En qué condiciones la traducción de variables técnicas a recursos educativos facilita su interpretación por estudiantes y docentes?
- P3. ¿Cómo participan las comunidades en la definición de variables, contenidos, permisos e interpretación del huerto?
- P4. ¿Qué capacidades técnicas, organizativas y económicas permiten extender el huerto escolar hacia una Smart Village ancestral?

La hipótesis tecnológica es que una capa explícita de asociaciones y procedencia reduce ambigüedades de interpretación. La hipótesis educativa es que el uso pedagógico acompañado mejora la lectura de evidencia. La proposición territorial es que el control comunitario y la pertinencia local favorecen continuidad y apropiación. Las tres son hipótesis a contrastar; no resultados del proyecto.

## 4 Arquitectura tecnológica desarrollada

El backend utiliza FastAPI y modelos Pydantic, con MongoDB como persistencia y bibliotecas Motor y PyMongo en las dependencias. La API se organiza por dominios: consulta, diagnóstico, asociaciones de sensores, carteles educativos, mediciones educativas, plantas, registros Hanna, equipos Hanna y campañas. La separación facilita distinguir datos de observación, configuración y presentación [S2–S6].

El repositorio contiene dos interfaces estáticas en HTML, CSS y JavaScript. frontend reúne la experiencia visual educativa del huerto; frontend2 incorpora administración de asociaciones, mediciones, importaciones, equipos, campañas y carteles. La documentación de instalación denomina activa a frontend2 y legacy a frontend. Para una publicación debe precisarse qué interfaz fue efectivamente utilizada en cada actividad y fecha [S1, S7].

El flujo lógico puede describirse así: fuentes instrumentales o manuales → colecciones diferenciadas → identidad y asociación de variables → consulta educativa → gráficos y carteles → interpretación humana. La conexión entre instrumento y lenguaje educativo es una capa explícita, no una equivalencia implícita basada únicamente en el nombre de una variable.

### Componentes y alcance verificable

- Observaciones ambientales. Consulta de lecturas atribuidas a equipos Zentra; el código contempla variables de temperatura, humedad relativa, contenido de agua del suelo y humectación foliar. La adquisición física y el mecanismo completo de transmisión desde el instrumento hasta la base requieren documentación adicional.
- Asociaciones de sensores. Relacionan localidad, establecimiento, equipo, sensor, variable técnica y clave educativa. Existen propuestas con niveles de confianza y asociaciones provisionales cuando falta ubicación o profundidad. Una asociación provisional no acredita una ubicación física confirmada.
- Importación Hanna. Procesa exportaciones del HI981420 con metadatos, serie del equipo, fechas y estadísticas de pH, conductividad eléctrica y temperatura. Los registros se almacenan separados de las lecturas ambientales y de las mediciones de plantas.
- Seguimiento vegetal. Registra altura positiva por planta, fecha, localidad y ciclo; admite longitud de raíz y observaciones. La interfaz contempla hasta veinte plantas por huerto y promedios diarios. La existencia de un campo de raíz no demuestra que haya un protocolo de medición radicular validado.
- Campañas. Representan planificación, activación, finalización y cancelación, con fechas, observaciones, revisión y registro de cambios. Se mantienen alias para documentos históricos de la colección campania.
- Recursos educativos. El catálogo relaciona claves técnicas con nombres legibles y visualizaciones; los rangos pueden depender de la campaña. Estos rangos deben documentarse agronómicamente antes de interpretarlos como recomendaciones.

No se identificó, dentro del alcance revisado, una demostración de control automático del riego, modelos predictivos entrenados o inteligencia artificial aplicada. El reporte caracteriza la capacidad de observación y apoyo a decisiones; la automatización y la predicción son posibles líneas futuras.

## 5 Variables y calidad científica de los datos

El catálogo inicial contiene once claves educativas: temperatura del aire, humedad del aire, humedad de hojas, temperatura de la tierra, temperatura bajo tierra, humedad de la tierra, pH del agua, sales del agua, temperatura del agua, altura de planta y largo de raíz [S4]. Un catálogo disponible no implica que todas las variables tengan datos en todos los sitios.

Los modelos ATMOS 14, TEROS 12 y TEROS 21 aparecen en las reglas de asociación. Su presencia en el código debe contrastarse con un inventario físico de sensores, números de serie, ubicación, profundidad, fecha de instalación, mantenimiento y calibración. Dos temperaturas de suelo no son intercambiables sin conocer profundidad y exposición.

La conductividad eléctrica, expresada en mS/cm, se presenta pedagógicamente como sales del agua. Científicamente debe conservarse la denominación conductividad eléctrica: no equivale a una concentración de sales determinada sin una relación de conversión justificada. Del mismo modo, el contenido volumétrico de agua convertido a porcentaje no es la misma magnitud que la humedad relativa del aire o un índice de humectación foliar.

El importador Hanna tolera diferentes codificaciones y separadores decimales, elimina caracteres nulos, identifica metadatos y clasifica valores sospechosos. Entre sus reglas están pH no numérico o fuera del intervalo aceptado por el código, conductividad negativa y temperatura media igual o inferior a 0 °C o igual o superior a 50 °C. Son reglas operativas del programa; una temperatura marcada puede ser físicamente plausible según el sitio y debe revisarse. La marca de calidad no reemplaza calibración ni validación metrológica [S5].

Para la investigación se propone mantener tres capas: archivo original con huella digital y permisos; datos normalizados con procedencia y marcas de calidad; y conjunto analítico con criterios de inclusión versionados. La deduplicación por serial Hanna y fecha y hora local favorece la consistencia, pero exige comprobar zona horaria, cambios de hora y resolución temporal. Deben preservarse hora original, zona o desplazamiento y una marca UTC normalizada cuando corresponda.

### Diccionario mínimo para el conjunto analítico

- Identidad: sitio, establecimiento, huerto, campaña, planta o sensor, serie del instrumento y responsable codificado.
- Medición: variable, valor, unidad original, unidad normalizada, fecha y hora, profundidad o ubicación y método.
- Calidad: estado, motivo de sospecha, faltante, corrección aplicada, versión del procedimiento y calibración asociada.
- Procedencia y gobernanza: archivo o registro original, fecha de importación, permiso de acceso, usos autorizados y responsable de custodia.

No se estimaron medias ambientales, correlaciones ni tendencias productivas: no se dispuso de una exportación empírica auditada con tamaño muestral, cobertura y procedencia suficientes. Cualquier análisis posterior debe comenzar por un reporte de completitud, intervalos de muestreo, duplicados, discontinuidades y cambios de instrumento.

## 6 Verificación técnica y resultados documentados

El 7 de noviembre de 2026 se ejecutó desde la raíz del proyecto la suite existente mediante backend/.venv/bin/python -m pytest backend/tests -q. El resultado fue 179 pruebas aprobadas, 4 fallidas y 1 omitida, para un total de 184 casos. Esta ejecución demuestra comportamiento local bajo las condiciones de las pruebas; no certifica el funcionamiento de instalaciones reales o una base de producción. Parte de la suite utiliza sustitutos de MongoDB.

### Discrepancias observadas

- Cancelación de campaña. test_campaign_can_be_cancelled_with_explicit_confirmation falla al esperar estado cancelada tras enviar únicamente confirmar=true. El contrato actual requiere información adicional; debe determinarse si la prueba quedó desactualizada o si existe una incompatibilidad para clientes históricos.
- Edición histórica. test_legacy_object_id_and_missing_dates_can_be_edited_without_inventing_data falla porque una observación enviada como cadena vacía conserva el texto previo. Deben revisarse la semántica de borrado y los alias de compatibilidad.
- Integración educativa. test_frontend_uses_educational_keys_without_demo_or_local_storage_fallback espera una cadena literal que no aparece en la versión actual de app.js. Esta discrepancia estática no demuestra por sí sola que la interfaz utilice datos simulados durante la operación.
- Recurso visual. test_clean_background_is_copied_without_altering_the_original detecta una huella SHA256 distinta para un fondo recortado. Se debe comprobar el cambio del recurso y actualizar la referencia solo si fue intencional.
- Prueba omitida. El flujo DOM y HTTP de campañas requiere JSDOM_PATH y no se ejecutó en esta revisión.

La suite emitió además una advertencia de obsolescencia relativa a la integración de TestClient y httpx. No se modificó el software como parte de la elaboración del reporte. Las causas de las cuatro discrepancias quedan sujetas a diagnóstico y corrección antes de afirmar que la verificación integral es satisfactoria.

La documentación frontend2/ENDPOINTS_REQUERIDOS.md y una sección de frontend2/README.md indican que las asociaciones no están implementadas, mientras el código actual registra su router. Esta divergencia exige actualizar la documentación y vincular cualquier descripción científica a una versión concreta [S1, S2].

El archivo datos-demo.js contiene definiciones y valores de referencia y es importado por la aplicación educativa. Su nombre no basta para concluir que los gráficos muestran datos simulados; sí hace necesario auditar y documentar el origen de cada valor presentado. Las capturas de pantalla y la ilustración conceptual de la ficha no deben presentarse como resultados experimentales.

## 7 Pueblos originarios y gobernanza de la investigación

La integración intercultural requiere evidencia de quién define el problema, quién decide qué se registra y quién participa en la interpretación. Agregar vocabulario local o imágenes culturales a un tablero no acredita codiseño. Se propone que una instancia acordada con cada comunidad participe en objetivos, contenidos, evaluación, acceso a datos y comunicación de resultados.

El proceso debe comenzar por identificar interlocutores y formas legítimas de representación, sin presumir que un participante puede autorizar por toda una comunidad. Deben acordarse compensaciones o reciprocidades, modalidades de devolución y condiciones de revisión de materiales. El consentimiento individual para participar y los acuerdos colectivos sobre conocimientos tienen alcances distintos y deben documentarse de forma diferenciada.

Para actividades con estudiantes se requieren revisión ética institucional cuando corresponda, consentimiento de responsables y asentimiento apropiado a la edad. Los datos de desempeño y testimonios deben separarse de las lecturas ambientales. No se deben publicar nombres, rostros, voces o localizaciones sensibles sin el permiso correspondiente. La participación educativa no debe condicionarse a aceptar participar en la investigación.

### Instrumentos de participación propuestos

- Cartografía participativa del huerto y del agua para identificar problemas, espacios y restricciones de difusión.
- Conversaciones y recorridos con personas reconocidas por la comunidad para documentar prácticas que ellas decidan compartir.
- Talleres de interpretación conjunta donde una serie instrumental y una observación local puedan coincidir, complementarse o discrepar sin forzar equivalencias.
- Revisión comunitaria de carteles, términos, imágenes y narraciones; traducción a lenguas pertinentes solo con hablantes y revisores autorizados.
- Registro de decisiones que muestre qué aportes modificaron efectivamente variables, interfaz, actividades o reglas de uso.

No se propone validar el conocimiento ancestral únicamente por concordancia con sensores. Sus criterios de legitimidad y transmisión deben explicitarse con sus portadores. Los desacuerdos pueden ser resultados relevantes del estudio y deben discutirse sin jerarquizar automáticamente un sistema de conocimiento sobre otro.

La gobernanza de datos debe definir categorías públicas, comunitarias, restringidas y no registrables; responsables de custodia; permisos de reutilización; mecanismos de retiro dentro de límites explícitos; y devolución en formatos accesibles. Debe acordarse cómo reconocer contribuciones comunitarias y autorías según aportes reales. CARE y FAIR sirven de orientación, pero no se puede declarar su cumplimiento sin procedimientos y evidencia de aplicación [2, 3].

## 8 Metodología de investigación propuesta

Se propone un estudio de casos múltiples con métodos mixtos, articulado con ciclos de diseño, uso y revisión participativa. Cada sitio debe describirse por condiciones ambientales, infraestructura, cultivo, disponibilidad de agua, conectividad, organización y contexto educativo. Los sitios se seleccionarán por criterios explícitos; no se presume equivalencia entre localidades ni asignación aleatoria.

La primera fase reconstruirá el desarrollo: versiones, requisitos, decisiones de diseño, inventario físico, fuentes de datos y cambios de interfaz. La segunda acordará preguntas y protocolos con escuelas y comunidades. La tercera recogerá evidencia durante campañas completas o períodos justificados. La cuarta integrará análisis técnico, agronómico, educativo y cualitativo, con devolución local antes del envío editorial.

### Evaluación técnica

Medir completitud como observaciones válidas recibidas divididas por observaciones esperadas, definiendo previamente frecuencia, horario y cobertura. Registrar disponibilidad del servicio, latencia de API, retraso desde la medición, fallos de importación, duplicados y tiempo de recuperación. Contrastar una muestra de valores con instrumentos de referencia y reportar error, sesgo y condiciones de comparación; no fijar tolerancias sin atender al instrumento y al uso.

### Evaluación agronómica e hídrica

Definir especie, variedad, sustrato, superficie, densidad, manejo, fechas y tratamientos. La unidad experimental debe corresponder a la unidad que recibe el manejo: si el riego se asigna a una cama, las plantas de esa cama son submuestras. Las mediciones repetidas de una planta no son réplicas independientes. Registrar pérdidas y sus causas.

Para evaluar agua se necesita caudal medido o volumen aplicado por unidad experimental y período. La humedad del suelo por sí sola no mide ahorro hídrico. La productividad del agua puede expresarse como masa cosechada comercializable dividida por volumen aplicado, con unidades kg/m³. Un ahorro relativo requiere un comparador válido y condiciones de cultivo comparables. Estas métricas son propuestas, sin valores calculados para Huerto2027.

### Evaluación educativa y cultural

Aplicar tareas de lectura de gráficos e interpretación del huerto antes y después del uso, con rúbricas revisadas por docentes y evaluación de adecuación por edad. Registrar exposición a actividades, asistencia y apoyos. Cuando sea viable, incorporar comparación entre grupos o implementación escalonada. Una mejora pre y pos sin comparación no permite atribución causal firme.

La pertinencia cultural se estudiará mediante entrevistas, observación y revisión de productos con participantes. Las dimensiones se acordarán localmente: control sobre contenidos, reconocimiento, uso de lengua, utilidad y posibilidad de disentir, por ejemplo. No se propone reducirlas a un índice universal ni equiparar satisfacción con legitimidad cultural.

### Análisis e integración

Predefinir resultados principales, exclusiones y tratamiento de faltantes. Para crecimiento longitudinal considerar modelos que representen repetición por planta y agrupación por cama o sitio, siempre que el número de unidades independientes lo permita. Con pocos sitios, priorizar estimaciones descriptivas y análisis por caso antes que modelos complejos inestables. Reportar tamaños de efecto e incertidumbre; calcular potencia con un efecto de interés y estructura de agrupación justificados.

Analizar material cualitativo mediante un procedimiento explícito de codificación, memorias analíticas y contraste con participantes. Integrar hallazgos en una matriz que relacione observación instrumental, interpretación educativa, interpretación comunitaria y decisión tomada. La triangulación examinará convergencias y desacuerdos, sin asumir que múltiples fuentes garantizan verdad por sí mismas.

## 9 Contribución científica y límites

La contribución técnica verificable es una arquitectura que mantiene fuentes heterogéneas diferenciadas y las vincula con claves educativas y campañas. La contribución conceptual propuesta es situar esa arquitectura dentro de relaciones de aprendizaje, cuidado del agua y autoridad comunitaria. La originalidad internacional de esta combinación necesita una revisión bibliográfica ampliada; no corresponde afirmar que sea la primera plataforma de su tipo.

El paso hacia una Smart Village ancestral puede estudiarse como una cadena de condiciones: observaciones confiables, interpretación situada, decisiones compartidas, capacidades de mantenimiento y beneficios definidos por la comunidad. La plataforma aporta herramientas para las primeras etapas. Las etapas territoriales deben demostrarse mediante prácticas y resultados que excedan el número de sensores o usuarios registrados.

Las principales limitaciones actuales son la ausencia de una base empírica auditada para este informe; falta de inventario físico contrastado; falta de registros examinados de participación y acuerdos; documentación parcialmente desactualizada; cuatro discrepancias en pruebas; y ausencia de evaluación longitudinal educativa, hídrica y cultural. No se asigna un nivel formal de madurez tecnológica sin evidencias de entorno, integración y validación.

Para el uso sostenido deben verificarse autenticación, permisos por rol, protección de operaciones administrativas, copias de seguridad, recuperación y gestión de credenciales. La revisión de main.py y las rutas seleccionadas no constituye una auditoría de estos controles. La configuración de CORS no reemplaza autorización. La conectividad limitada, el mantenimiento y el costo total por sitio también requieren evaluación específica antes de escalar.

## 10 Propuesta de manuscrito científico

### Título propuesto

Huerto2027 como infraestructura sociotécnica para una Smart Village ancestral en Tarapacá

### Resumen propuesto para un artículo de desarrollo

Los huertos escolares pueden articular observación ambiental, educación situada y participación territorial, pero la incorporación de tecnologías digitales plantea desafíos de trazabilidad e interpretación. Este trabajo describe la arquitectura de Huerto2027 y propone un marco para investigar su proyección hacia una Smart Village ancestral. Se realizó una revisión del repositorio y su documentación, complementada con pruebas automatizadas locales. El sistema integra consultas de sensores ambientales, importación de registros Hanna de calidad del agua, mediciones manuales de plantas, campañas de cultivo y variables educativas mediante una API y persistencia documental. La suite examinada registró 179 pruebas aprobadas, cuatro fallidas y una omitida. Estos resultados caracterizan el estado del software y no representan una validación agronómica, educativa o cultural. Se formula un protocolo de casos múltiples con métodos mixtos para evaluar calidad de datos, aprendizaje, uso del agua y participación comunitaria. Se propone comprender la Smart Village ancestral como una infraestructura territorial cuya pertinencia depende de la autoridad comunitaria sobre prioridades, conocimientos y datos. La principal contribución es la descripción trazable del desarrollo y una agenda de evaluación que relaciona ingeniería, educación y gobernanza indígena.

Palabras clave: huerto escolar; Internet de las cosas; educación intercultural; gobernanza indígena de datos; Smart Village; Tarapacá.

### Estructura editorial sugerida

1. Introducción: problema territorial, estado del arte y vacío de investigación delimitado.
2. Marco conceptual: Smart Villages, educación situada y gobernanza de conocimientos y datos.
3. Contexto y métodos: sitios confirmados, participantes, desarrollo, evaluación y ética.
4. Arquitectura: fuentes, modelos, asociaciones, campañas e interfaz.
5. Resultados: funcionalidades verificadas y pruebas; resultados de campo solo cuando estén disponibles.
6. Discusión: alcances, comparación con literatura, pertinencia intercultural y sostenibilidad.
7. Conclusiones: contribución demostrada y condiciones pendientes de evaluación.
8. Declaraciones: autorías y contribuciones, financiamiento confirmado, conflictos, ética, disponibilidad de datos y código.

El resumen es una base para un artículo de desarrollo. Un manuscrito que afirme codiseño o impacto debe incorporar primero los métodos y resultados correspondientes. La selección de revista se realizará al definir si el aporte principal es ingeniería, educación intercultural o desarrollo territorial; la revisión realizada no evaluó políticas ni adecuación de revistas concretas.

## 11 Hoja de ruta para convertir el desarrollo en publicación

### Etapa A Consolidación de evidencia

Confirmar título oficial, adjudicación, instituciones, responsables, establecimientos y cronología. Elaborar inventario físico y mapa de flujos de adquisición. Congelar una versión del software, resolver las discrepancias de pruebas y actualizar instrucciones. Archivar una ejecución reproducible con fecha, entorno y resultados completos.

### Etapa B Acuerdos y protocolo

Definir con escuelas y comunidades preguntas, beneficios, modalidades de participación y condiciones de registro. Formalizar revisión ética y acuerdos de datos. Establecer unidades experimentales, instrumentos, resultados principales y plan analítico. Acordar autorías y reconocimiento por contribuciones, con posibilidad de revisarlos al avanzar el trabajo.

### Etapa C Evidencia de campo

Recuperar series originales y documentar su cobertura. Aplicar control de calidad, inventario de calibración y armonización temporal. Registrar campañas y decisiones de manejo, actividades educativas y procesos de participación. Mantener separados los datos instrumentales, personales y los conocimientos con acceso restringido.

### Etapa D Análisis y escritura

Preparar figura de arquitectura, mapa de sitios autorizados, tabla de variables, diagrama de participantes, reporte de calidad y resultados con incertidumbre. Contrastar interpretaciones con participantes. Completar una revisión bibliográfica reproducible y seleccionar la revista. Revisar que título, resumen y conclusiones no excedan la evidencia.

### Productos necesarios antes del envío

- Versión reproducible del software y reporte de pruebas con discrepancias resueltas o limitaciones explicadas.
- Ficha por sitio e instrumento con trazabilidad y cobertura de observaciones.
- Protocolo, dictamen ético o determinación institucional aplicable y acuerdos comunitarios.
- Conjunto analítico documentado y condiciones de disponibilidad, con acceso restringido cuando corresponda.
- Evidencia del proceso de participación y devolución; contribuciones de autores y colaboradores.
- Tablas y figuras que separen datos observados, inferencias y proyecciones.

## 12 Conclusión

Huerto2027 ofrece una base de ingeniería identificable para conectar observaciones del huerto con actividades educativas y gestión de cultivos. La revisión respalda una publicación centrada en arquitectura y desarrollo, con un protocolo explícito para evaluar sus resultados. La capacidad de integrar fuentes y traducirlas a variables educativas es un aporte describible y verificable, sujeto a las discrepancias técnicas identificadas.

Su orientación hacia una Smart Village ancestral adquiere contenido científico cuando la investigación demuestra cómo las comunidades intervienen en decisiones, controlan el uso de sus conocimientos y definen los beneficios territoriales. Esa contribución debe construirse y documentarse junto con los pueblos participantes. La siguiente etapa consiste en reunir evidencia empírica y acuerdos que permitan evaluar esta propuesta sin anticipar sus resultados.

## Referencias verificadas

[1] International Telecommunication Union. Smart Villages and Smart Islands in Asia Pacific. Recurso institucional, consulta 7 de noviembre de 2026. https://www.itu.int/en/ITU-D/ICT-Applications/Pages/Initiatives/ASP/Smart-Islands/Smart-Islands-Initiative.aspx

[2] Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., et al. (2020). The CARE Principles for Indigenous Data Governance. Data Science Journal, 19, 43. https://doi.org/10.5334/dsj-2020-043

[3] Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data, 3, 160018. https://doi.org/10.1038/sdata.2016.18

[4] Naciones Unidas. (2007). Declaración de las Naciones Unidas sobre los Derechos de los Pueblos Indígenas. Página institucional de la declaración, consulta 7 de noviembre de 2026. https://www.un.org/development/desa/indigenouspeoples/declaration-on-%20the-rights-of-indigenous-peoples.html

La bibliografía sustenta el encuadre inicial. Para el artículo debe ampliarse hacia estudios empíricos de huertos escolares, agricultura digital en zonas áridas, investigación intercultural y experiencias de los pueblos participantes, con estrategia de búsqueda y criterios de selección documentados.
