# Huerto Vivo Escolar: plataforma IoT y propuesta de evaluación de su utilidad para la enseñanza en educación básica

**Informe técnico preparatorio para una publicación científica**  
**Fecha:** 7 de noviembre de 2026  
**Versión:** 1.0 — documento de trabajo  
**Autoría, afiliaciones y financiamiento:** por completar por el equipo del proyecto.  
**Aplicación de referencia:** https://labancestral.cl/huerto2027/

## Resumen

Huerto Vivo Escolar es un proyecto que integra registros instrumentales y mediciones manuales de huertos escolares en una plataforma de consulta con intención educativa. La documentación y los componentes de software revisados contemplan fuentes Zentra, importación de registros del equipo Hanna HI981420, seguimiento del crecimiento de plantas y gestión de campañas de cultivo. La interfaz organiza las variables en aire, planta, tierra y raíces, y agua del estanque, y permite consultar mediciones e históricos asociados a localidades. Este informe sistematiza los antecedentes discutidos en el chat del proyecto y distingue las capacidades documentadas, las propuestas de desarrollo y los aspectos aún no verificados. El problema de investigación priorizado es la utilidad de la plataforma para la labor docente en 3.º y 4.º básico: disponer de datos no demuestra por sí mismo que se facilite la enseñanza. Se propone evaluar tareas concretas de preparación y uso de materiales, considerando tiempo total, calidad curricular, correcciones, uso en aula y continuidad de utilización. Un asistente conversacional basado en Claude se plantea como extensión posible, sin atribuirle implementación ni resultados. El documento ofrece una base técnica y metodológica para preparar un estudio empírico; no constituye un artículo de resultados ni una revisión bibliográfica.

**Palabras clave:** huerto escolar; Internet de las cosas; enseñanza básica; utilidad docente; adopción tecnológica; inteligencia artificial educativa.

## 1. Propósito, alcance y procedencia de la información

El propósito es organizar los antecedentes disponibles y establecer qué evidencia permitiría iniciar una publicación científica sobre el proyecto. La fuente principal es la conversación de trabajo con su responsable, complementada con una revisión descriptiva de archivos locales del sistema.

Se emplean tres categorías de evidencia:

- **Documentado en el proyecto:** capacidad identificada en código o documentación local. No equivale a funcionamiento verificado en producción.
- **Propuesto en la conversación:** idea de desarrollo o investigación, aún sin evidencia de implementación.
- **Pendiente de confirmar:** información de terreno, despliegue, uso o resultados que no fue aportada ni comprobada.

Durante la revisión anterior del chat no fue posible inspeccionar la aplicación publicada mediante las herramientas disponibles. Ese hecho no permite concluir que el sitio esté fuera de servicio. Tampoco se ha verificado que el contenido del repositorio coincida íntegramente con la versión desplegada.

No se realizaron entrevistas, observaciones de clases, análisis de una base de datos de producción ni pruebas de eficacia educativa. No se efectuó una revisión de literatura para este informe. Por ello, no se presentan afirmaciones de novedad científica, efectos causales ni resultados de adopción.

## 2. Contexto y problema que orienta la investigación

El proyecto utiliza un huerto escolar instrumentado como fuente de información sobre plantas y condiciones de su entorno. Su presentación visual relaciona ciencia, territorio y comunidad. En la configuración local aparecen Pica, Colchane, Camiña, Huara, La Tirana y Huayquique; esta lista expresa localidades contempladas por el software y no confirma seis instalaciones operativas.

La discusión comenzó con la posibilidad de investigar aprendizaje científico y sostenibilidad mediante datos del huerto. Posteriormente se consideró un tutor de inteligencia artificial. La retroalimentación del responsable del proyecto precisó un criterio central: la tecnología debe facilitar la labor de enseñanza del profesor, quien necesita abordar contenidos curriculares concretos de Ciencias Naturales, Matemática y otras asignaturas.

La disponibilidad de sensores, gráficos o un chat no acredita ese beneficio. Una actividad puede resultar atractiva y, al mismo tiempo, exigir al profesor más preparación, revisión y coordinación. La generación de materiales tampoco constituye por sí sola una ventaja frente a sus recursos habituales.

El problema propuesto es, por tanto, determinar bajo qué condiciones esta plataforma permite preparar y desarrollar tareas de enseñanza con una carga de trabajo aceptable y materiales pertinentes. La continuidad de uso debe analizarse junto con las exigencias de mantenimiento del huerto y del sistema.

## 3. Descripción técnica del sistema

### 3.1. Organización funcional

La estructura local comprende una interfaz educativa, una interfaz administrativa y un servicio de datos implementado con FastAPI y MongoDB. Las interfaces utilizan HTML, CSS y JavaScript. La descripción corresponde al proyecto local; la infraestructura y configuración de producción requieren documentación independiente.

El flujo funcional previsto puede resumirse así:

**Fuentes instrumentales y manuales → almacenamiento y asociaciones → consulta por huerto y variable educativa → presentación de mediciones e históricos.**

La gestión de campañas proporciona contexto de cultivo. El vínculo completo entre cada medición, planta y campaña debe comprobarse antes de utilizarlo como garantía de trazabilidad científica.

### 3.2. Fuentes de información

| Fuente | Capacidad documentada | Aspectos pendientes |
|---|---|---|
| Zentra | Asociación de equipos y sensores con variables educativas y consulta de lecturas. | Modelos instalados, mecanismo de adquisición, intervalo de muestreo, sincronización, precisión y conectividad. |
| Hanna HI981420 | Importación de archivos CSV, identificación de equipos y tratamiento de registros duplicados o sospechosos. | Procedimiento efectivo de descarga, periodicidad, calibración y responsable de carga. |
| Medición manual | Registro de altura por número de planta, fecha y ciclo; campos de longitud de raíz y observaciones. | Protocolo de medición, identidad persistente de cada planta y unidad de observación de la longitud de raíz. |

La documentación administrativa contempla 20 plantas por huerto. Ese número describe el formulario y no acredita el tamaño de una muestra de investigación. El modelo de entrada permite registrar alturas individuales y una longitud de raíz a nivel del registro diario; no debe suponerse una serie individual de raíces por planta sin verificar su uso.

La plataforma combina fuentes con modalidades de actualización diferentes. No corresponde describir todos los datos como automáticos o en tiempo real sin comprobar latencias y procedimientos.

### 3.3. Variables educativas

| Grupo visual | Variables contempladas |
|---|---|
| Aire | Temperatura y humedad del aire. |
| Planta | Humedad de hojas y altura de planta. |
| Tierra y raíces | Temperatura de la tierra, temperatura bajo tierra, humedad de la tierra y longitud de raíz. |
| Agua del estanque | pH, sales y temperatura del agua. |

Para la publicación se requiere un diccionario que vincule cada etiqueta educativa con la magnitud física, unidad, sensor, ubicación, profundidad cuando corresponda y método de medición. Por ejemplo, la etiqueta «sales» debe relacionarse con la variable técnica que realmente entregue el instrumento, sin tratar distintas magnitudes como equivalentes.

### 3.4. Consulta y visualización

La interfaz educativa contempla selección de localidad, una escena ilustrada del huerto y carteles asociados a sus componentes. El panel de detalle presenta valor, unidad, fuente, fecha y una explicación de la variable. Existen opciones de historial de 24 horas, 7 días y 30 días, y referencias a rangos de campaña.

La documentación señala que la ausencia de lecturas debe mostrarse como falta de disponibilidad y no sustituirse silenciosamente por valores demostrativos. Este comportamiento deberá comprobarse en el despliegue utilizado para la investigación.

### 3.5. Administración y campañas

La administración contempla asociaciones entre sensores y variables, mediciones manuales, carga de archivos Hanna y gestión de campañas. Las campañas incluyen cultivo, fechas, observaciones, estados y resultados finales; también se contemplan rangos de variables e historial de cambios.

Se observó documentación con referencias a endpoints de asociaciones todavía pendientes, mientras el repositorio contiene modelos y rutas relacionados con esa función. Esta discrepancia impide usar los archivos README como única prueba del estado funcional y hace necesaria una verificación de la versión evaluada.

No se ha confirmado quién administra estas funciones ni cuánto tiempo requieren. Tampoco se ha acreditado control automático de riego, dosificación o actuación sobre el huerto. El alcance verificado aquí es principalmente de registro, organización y consulta.

## 4. Estado de desarrollo y límites de las afirmaciones

| Componente o resultado | Estado para este informe |
|---|---|
| Integración de fuentes, asociaciones y visualización | Documentada en archivos locales; operación en producción pendiente de verificar. |
| Gestión de campañas y crecimiento | Documentada; integridad longitudinal de los registros pendiente de auditar. |
| Uso efectivo por profesores de 3.º y 4.º básico | No documentado empíricamente en el chat. |
| Alineación curricular validada | Pendiente de verificar con programas oficiales y revisión docente. |
| Chat basado en Claude | Propuesta discutida; implementación no verificada. |
| Generación de guías y evaluaciones | Casos de uso propuestos, sin evaluación de calidad o utilidad. |
| Ahorro de tiempo, aprendizaje y adopción sostenida | Sin evidencia empírica disponible. |

## 5. Propuesta de valor docente que debe ponerse a prueba

El punto de entrada propuesto es una tarea de enseñanza. Un ejemplo surgido en la conversación fue: «Mañana debo trabajar lectura de gráficos en 4.º básico. Necesito una actividad de 45 minutos y una guía para imprimir».

Una respuesta útil podría incluir un gráfico legible, una explicación breve, preguntas graduadas, espacio para respuestas, pauta de corrección y actividad de cierre. El contenido debe corresponder al nivel y objetivo seleccionado. Su utilidad dependerá de la revisión y adaptación que todavía deba realizar el profesor.

El inventario del chat reunió solicitudes de medición, tablas y gráficos, operaciones, contenidos sobre plantas, lectura y escritura, adaptación de materiales y evaluación. Estas solicitudes constituyen hipótesis de necesidad, no un levantamiento validado con docentes ni un mapa curricular confirmado.

Se proponen tres condiciones de valor: pertinencia para una clase próxima, reducción del trabajo total y uso viable en el aula. El aporte específico de los datos del huerto debe evaluarse frente a los recursos que el profesor ya utiliza. No se debe forzar su incorporación cuando no contribuyen al objetivo de enseñanza.

## 6. Función propuesta de un asistente de inteligencia artificial

Se discutió la posibilidad de incorporar Claude para apoyar la preparación y adaptación de materiales. La primera orientación sería hacia el docente, quien selecciona el objetivo y revisa los productos antes de utilizarlos. No se presupone interacción autónoma de menores con el modelo.

La propuesta comprende selección de curso, asignatura y objetivo; consulta de registros pertinentes; generación de un material editable; ajustes de extensión y dificultad; y revisión docente. Los documentos curriculares deben estar identificados por versión y fuente oficial. Si faltan datos del huerto, el sistema deberá comunicarlo y distinguir cualquier ejemplo sintético.

Esta extensión requiere preservar procedencia, fechas, unidades y límites de los datos. Para reproducir una evaluación deberán registrarse proveedor, identificador del modelo, fecha de acceso, instrucciones, configuración disponible, contexto entregado y material producido. Los registros deben excluir datos personales innecesarios.

El aporte científico potencial reside en evaluar el diseño de ese apoyo y sus condiciones de utilidad. La elección de Claude es una decisión de implementación; no constituye evidencia de superioridad ni de novedad.

## 7. Preguntas y objetivos de investigación

**Pregunta principal propuesta:** ¿En qué condiciones una plataforma de huerto escolar instrumentado facilita la preparación y el desarrollo de tareas de enseñanza de profesores de 3.º y 4.º básico?

**Pregunta específica para una eventual extensión con IA:** ¿Qué cambios se observan en el tiempo de preparación, la calidad de los materiales y su utilización en aula cuando los docentes incorporan el asistente a su procedimiento habitual?

**Objetivo general:** evaluar la utilidad docente y las condiciones de uso continuado de la plataforma en tareas curriculares delimitadas.

**Objetivos específicos:**

1. Caracterizar la infraestructura, procedencia y calidad de los datos disponibles.
2. Identificar necesidades recurrentes de preparación y enseñanza con profesores participantes.
3. Diseñar y validar casos de uso acotados y sus materiales.
4. Comparar esfuerzo de preparación y calidad de productos con el procedimiento habitual.
5. Analizar utilización en aula, repetición voluntaria de uso y necesidades de soporte.

Los cambios en aprendizaje pueden incorporarse en una fase posterior con instrumentos y diseño adecuados. No deben confundirse con utilidad percibida ni con satisfacción del docente.

## 8. Diseño metodológico propuesto

Se propone un estudio piloto de métodos mixtos, orientado a factibilidad y utilidad. No se fija un número de participantes sin conocer establecimientos, disponibilidad y propósito analítico. El piloto permitirá estimar variabilidad y requisitos de un estudio posterior.

### Fase 1. Caracterización y diagnóstico

Documentar instalaciones, fuentes, campañas, responsables y soporte. Observar cómo profesores preparan una clase próxima y recoger materiales habituales. Identificar tareas recurrentes y las dificultades que ellos reconocen, evitando introducir la aplicación como solución antes de conocer el problema.

### Fase 2. Selección y preparación del caso de uso

Elegir un objetivo curricular verificable y una tarea de preparación. Comprobar si los datos disponibles aportan al contenido. Preparar el flujo de uso y una rúbrica de calidad con participación docente. Fijar antes del piloto criterios de pertinencia, errores inaceptables y condiciones para continuar o rediseñar.

### Fase 3. Comparación de preparación

Cuando sea viable, cada docente realizará tareas comparables con su procedimiento habitual y con apoyo de la aplicación. Se alternará el orden para reducir efectos de familiarización. Deben documentarse experiencia previa, complejidad, recursos disponibles y ayuda recibida.

El tiempo incluirá búsqueda, generación, revisión, corrección, adaptación y preparación final. La capacitación inicial y el soporte recurrente se registrarán por separado. Así se evita presentar como ahorro un desplazamiento de trabajo hacia otra persona o etapa.

### Fase 4. Uso en aula y seguimiento

Registrar si el material se utilizó, qué partes se modificaron y qué dificultades aparecieron. Observar su adecuación al tiempo y nivel del curso. Realizar seguimiento durante un período explícito que ofrezca oportunidades reales de nueva utilización. Distinguir uso solicitado por el equipo de investigación de uso iniciado por el profesor.

### Fase 5. Análisis

Informar tiempos individuales y resúmenes con su dispersión. Una medida descriptiva posible es la diferencia entre tiempo habitual y tiempo con apoyo para tareas comparables; los porcentajes requieren explicitar denominador y condiciones. Un valor positivo solo representa ahorro si se mantiene una calidad aceptable.

La valoración de materiales debería realizarse, cuando sea posible, por revisores que desconozcan su procedencia, con criterios comunes y análisis del acuerdo. Las entrevistas y observaciones permitirán explicar barreras y beneficios. En un piloto pequeño se priorizará la descripción y la incertidumbre, evitando generalizaciones causales.

## 9. Indicadores e instrumentos

| Dimensión | Indicador propuesto | Instrumento o registro |
|---|---|---|
| Esfuerzo docente | Tiempo total hasta obtener material utilizable. | Registro de tareas y tiempos. |
| Calidad curricular | Correspondencia con objetivo, nivel, exactitud e instrucciones. | Rúbrica de revisión docente y disciplinar. |
| Correcciones | Cantidad, gravedad y tiempo de cambios requeridos. | Comparación de versiones y bitácora. |
| Uso en aula | Aplicación efectiva, adaptaciones y dificultades. | Observación y registro posterior. |
| Utilidad percibida | Beneficio reconocido frente a la forma habitual de trabajo. | Entrevista o cuestionario previamente definido. |
| Continuidad | Reutilización voluntaria en oportunidades disponibles. | Seguimiento y registros de uso consentidos. |
| Sostenimiento | Horas de soporte, mantenimiento e insumos. | Bitácora operativa y costos documentados. |
| Calidad de datos | Cobertura, faltantes, antigüedad e inconsistencias. | Auditoría por fuente y período. |

Las aperturas del sitio no equivalen a adopción. Una opinión positiva tampoco demuestra uso sostenido. La evaluación debe vincular indicadores con tareas y oportunidades concretas.

## 10. Calidad de datos, ética y reproducibilidad

Antes de investigar relaciones entre ambiente y crecimiento se requieren identificadores persistentes, protocolos de medición, unidades consistentes y registro de cambios de manejo. Deben documentarse calibraciones, fallos, reemplazos de sensores, trasplantes y cambios de solución o riego cuando correspondan.

Las observaciones repetidas de una misma planta o huerto no son réplicas independientes. Las comparaciones entre localidades pueden verse afectadas por cultivo, edad de las plantas, infraestructura y manejo. Las asociaciones observadas no demostrarán causalidad. Para estudiar eficiencia hídrica se necesitarían medidas de consumo y producción; la altura no basta.

El protocolo deberá someterse a la revisión ética institucional que corresponda antes de recoger datos de participantes. Se definirán consentimiento, protección de identidad, acceso, conservación y uso de registros. Si se incorpora evidencia de estudiantes menores de edad, se establecerán los procedimientos de autorización y asentimiento aplicables. Las respuestas estudiantiles suministradas a servicios externos deben minimizarse y desidentificarse.

La versión del software evaluada, el diccionario de datos, los instrumentos, las instrucciones del asistente y el plan de análisis deberán conservarse. La publicación de datos o conversaciones dependerá de permisos y condiciones de confidencialidad; reproducibilidad no implica divulgar información personal.

## 11. Ruta hacia una publicación científica

Con la evidencia actual es posible preparar una descripción del sistema y un protocolo de evaluación. Un artículo de resultados sobre utilidad docente requiere ejecutar el estudio. Tampoco puede afirmarse originalidad respecto de otros huertos instrumentados o asistentes educativos sin una revisión bibliográfica.

**Título provisional de un futuro estudio:** «Utilidad docente de una plataforma IoT de huerto escolar para la preparación de materiales de enseñanza en educación básica: estudio piloto».

Si la intervención incluye IA, el título y el método deberán explicitarlo. Si se evalúa solamente la plataforma actual, no debe atribuirse el resultado a una función conversacional inexistente.

La estructura sugerida del manuscrito es: introducción y antecedentes; contexto y arquitectura; método; resultados empíricos; discusión; limitaciones y conclusiones. La revisión bibliográfica pendiente debe cubrir huertos escolares, integración curricular, IoT educativo, carga de preparación docente, adopción de tecnología y asistentes generativos. Los contenidos de 3.º y 4.º básico se contrastarán con fuentes curriculares oficiales chilenas.

Antes de redactar resultados se necesita completar:

- Establecimientos, participantes, cursos y fechas efectivas.
- Inventario de sensores, instalación, cultivo y responsables de operación.
- Versión de la aplicación y demostración de sus funciones en el entorno evaluado.
- Calidad y cobertura de los datos utilizados.
- Objetivos curriculares, materiales e instrumentos validados.
- Procedimientos éticos, financiamiento, autoría y eventuales conflictos de interés.
- Mediciones de tiempo, calidad, uso y soporte; análisis y limitaciones.

## 12. Conclusiones del informe

Huerto Vivo Escolar dispone de una base técnica documentada para integrar registros de distintas fuentes y presentarlos con intención educativa. Su funcionamiento en terreno y su contribución a la enseñanza requieren evidencia adicional.

La retroalimentación del responsable del proyecto sitúa la utilidad docente como criterio central de desarrollo e investigación. La evaluación debe partir de contenidos y tareas reales, considerar el esfuerzo completo del profesor y comprobar uso efectivo, calidad y continuidad.

El asistente basado en Claude es una extensión posible que debe probarse con el mismo criterio. La siguiente etapa científicamente defendible consiste en caracterizar el despliegue y desarrollar un piloto de utilidad, sin presentar las expectativas de ahorro, adopción o aprendizaje como hallazgos.

## Anexo A. Fuentes internas y trazabilidad

Las siguientes fuentes son antecedentes del proyecto, no referencias científicas publicadas. Las rutas son relativas a la carpeta del proyecto y deberán acompañarse de una versión o identificador de revisión al preparar el manuscrito.

| Fuente | Información utilizada |
|---|---|
| Conversación del proyecto, hasta el 7 de noviembre de 2026 | Planteamiento de investigación, propuesta de IA, inventario de solicitudes y criterio de utilidad docente. |
| `frontend/README.md` | Consulta de variables, crecimiento y tratamiento previsto de datos ausentes. |
| `frontend/index.html` | Identidad del proyecto, selección de localidad, panel educativo e históricos. |
| `frontend/js/catalogo-carteles.js` | Agrupación visual y variables educativas. |
| `frontend2/README.md` | Administración, mediciones, importación Hanna y campañas; contiene información que requiere actualización. |
| `backend/app/models/sensor_associations.py` | Fuentes admitidas y asociaciones de variables. |
| `backend/app/models/plant_measurements.py` | Estructura y validaciones de mediciones manuales. |
| `backend/app/models/hanna_measurements.py` | Respuestas de importación y consulta de registros Hanna. |
| `backend/app/models/campaigns.py` | Estructura de campañas, estados, rangos e historial. |
| `backend/app/services/compatibility.py` | Localidades y compatibilidad de registros de campañas. |

## Anexo B. Información prioritaria para retroalimentación del equipo

1. ¿Cuántos huertos están operativos y cuál es la configuración física de cada uno?
2. ¿Qué sensores funcionan y desde cuándo hay registros utilizables?
3. ¿Quién mantiene el huerto, mide plantas y carga archivos?
4. ¿Qué hacen hoy los profesores y estudiantes con la aplicación durante una clase?
5. ¿Qué materiales o vinculaciones curriculares ya existen?
6. ¿Qué dificultades y beneficios han expresado los docentes, y cómo se registraron?
7. ¿Existe alguna implementación de IA que no haya sido descrita en el chat?
8. ¿Qué recursos sostienen la operación y qué condiciones se esperan al finalizar el financiamiento inicial?

Las respuestas permitirán actualizar este informe y delimitar un protocolo ajustado al proyecto real.
