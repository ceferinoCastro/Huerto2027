# Inventario de insumos para la publicación Huerto Vivo Escolar

Fecha de corte: 7 de noviembre de 2026

## 1 Propósito y criterios

Este inventario identifica los insumos disponibles para elaborar una publicación sobre el diseño, validación y despliegue territorial de Huerto Vivo Escolar. Separa la evidencia directamente localizada en el proyecto de la información comunicada por el responsable y de los antecedentes que todavía deben recopilarse.

Estados utilizados:

- **Disponible:** archivo, código, prueba o material localizado y utilizable.
- **Aportado:** antecedente comunicado por el responsable o respaldado inicialmente mediante fotografías, pendiente de organizar como registro científico.
- **Parcial:** existe evidencia, pero faltan metadatos, cobertura o verificación.
- **Faltante:** no fue localizado entre los materiales revisados.

## 2 Síntesis del inventario

| Área | Estado | Insumo principal | Uso en la publicación |
|---|---|---|---|
| Antecedentes científicos previos | Faltante | No se localizaron artículos del equipo en el repositorio | Fundamentar decisiones tecnológicas y novedad |
| Problema y contexto territorial | Parcial | Localidades configuradas, ficha y antecedentes del responsable | Introducción y descripción de los sitios |
| Diseño de software | Disponible | Backend, dos interfaces, modelos, servicios y API | Materiales y métodos, arquitectura |
| Selección de sensores | Parcial | Modelos y variables definidos en código | Diseño instrumental; falta inventario físico |
| Comunicaciones | Parcial | Dataloggers y asociaciones representados en software | Arquitectura; faltan protocolo y equipos físicos |
| Base de datos | Disponible en código | MongoDB, colecciones, índices y validaciones | Arquitectura de datos y trazabilidad |
| Prototipo Huayquique | Parcial | Sitio configurado y mencionado como piloto inicial | Fase de prototipado; faltan bitácoras y resultados |
| Pilotaje en cinco escuelas | Aportado | Funcionamiento informado en Colchane, Camiña, Huara, Pica y La Tirana | Despliegue territorial; falta ficha por sitio |
| Evidencia fotográfica | Disponible | 15 fotografías de actividades en un módulo escolar | Ilustrar instalación, medición y participación |
| Datos empíricos exportados | Faltante | No se localizaron CSV, XLSX o exportaciones de producción | Resultados de funcionamiento y calidad de datos |
| Verificación de software | Disponible con observaciones | Suite automatizada y ejecución local | Resultados técnicos y limitaciones |
| Capacitación y transferencia | Parcial | Fotografías, guía impresa visible y antecedente comunicado | Transferencia tecnológica; faltan actas y materiales |
| Accesibilidad | Parcial | Cambios de interfaz y estructura de pruebas | Describir diseño; falta auditoría específica |
| Evaluación pedagógica | Faltante | No hay encuestas ni resultados con profesores | Trabajo futuro y segunda publicación |
| Ética y permisos | Faltante | No se localizaron consentimientos ni permisos de imagen | Requisito antes de publicar fotografías de menores |

## 3 Insumos para los antecedentes científicos

### 3.1 Disponibles

- Reporte técnico y científico preliminar en `output/reporte_cientifico/`.
- Informe preparatorio en `docs/informe-tecnico-base-publicacion-huerto-escolar.md`.
- Referencias iniciales sobre Smart Villages, CARE y FAIR incluidas en el reporte preliminar.

### 3.2 Por recopilar

- Publicaciones científicas previas del equipo que originaron el diseño tecnológico.
- Informes o tesis sobre sensores, agricultura en zonas áridas, conectividad, riego y visualización.
- Ficha de cada publicación: referencia completa, DOI o enlace, objetivo, método, hallazgo y decisión de diseño derivada.
- Revisión bibliográfica sobre IoT agrícola, huertos escolares, despliegues rurales y visualización educativa.

### 3.3 Producto recomendado

Preparar una matriz de trazabilidad:

| Trabajo previo | Hallazgo | Requisito derivado | Componente implementado | Evidencia de verificación |
|---|---|---|---|---|

## 4 Insumos para el problema y el contexto territorial

### 4.1 Disponibles

- Configuración de seis localidades en el software: Pica, Colchane, Camiña, Huara, La Tirana y Huayquique.
- Ficha de divulgación `output/pdf/Ficha_Smart_Village_Moderna.pdf`.
- Mención de cinco establecimientos y del piloto inicial en Huayquique en `tmp/ficha-moderna/build.py`.
- Identificación institucional visible en materiales: LabAncestral, Universidad Arturo Prat y ANID.
- Antecedente aportado por el responsable: sistema operativo en cinco establecimientos de Colchane, Camiña, Huara, Pica y La Tirana.

### 4.2 Parciales o faltantes

- Nombre oficial de cada establecimiento.
- Separación entre localidad y comuna; La Tirana debe registrarse con su comuna.
- Coordenadas o caracterización geográfica publicable.
- Altitud, clima, radiación, disponibilidad de agua y conectividad por sitio.
- Matrícula, cursos participantes y responsables locales.
- Fechas de visitas, instalación, pilotaje, puesta en operación e inauguración.
- Número y nombre oficial del proyecto financiado.

### 4.3 Producto recomendado

Crear una ficha normalizada por establecimiento:

| Campo | Contenido esperado |
|---|---|
| Identificación | Escuela, localidad y comuna |
| Contexto | Altitud, clima, agua y conectividad |
| Instalación | Fecha, responsables y configuración |
| Operación | Periodo activo y responsable local |
| Participación | Cursos, profesores y actividades |

## 5 Insumos del diseño tecnológico

### 5.1 Arquitectura de software disponible

- Backend FastAPI en `backend/app/`.
- Persistencia MongoDB en `backend/app/db/mongodb.py`.
- Interfaz educativa en `frontend/`.
- Interfaz administrativa en `frontend2/`.
- Servidores locales y configuración de API.
- Requisitos de software en `backend/requirements.txt`.
- Instrucciones de instalación en `README_INSTALACION.md`.
- Historial Git con cinco revisiones visibles entre el 5 de septiembre y el 9 de octubre de 2026.

### 5.2 Funcionalidades documentadas en la API

Se localizaron rutas para:

- salud y diagnóstico;
- colegios, variables y sensores;
- últimas lecturas, resúmenes e históricos por localidad;
- variables educativas y sus históricos;
- asociaciones entre sensores y variables;
- carteles educativos;
- mediciones manuales de plantas y promedios;
- análisis e importación de archivos Hanna;
- administración y reemplazo de dataloggers Hanna;
- campañas, estados, correcciones e historial.

### 5.3 Fuentes y variables representadas

| Fuente | Modelo o modalidad | Variables identificadas |
|---|---|---|
| Zentra | ATMOS 14 | Temperatura y humedad relativa del aire |
| Zentra | TEROS 12 | Temperatura y contenido de agua del suelo |
| Zentra | TEROS 21 | Temperatura bajo tierra |
| Zentra | Sensor por confirmar | Humectación foliar |
| Hanna | HI981420 | pH, conductividad eléctrica y temperatura del agua |
| Manual | Medición de plantas | Altura y longitud de raíz |

El código define once claves educativas: temperatura del aire, humedad del aire, humedad de hojas, temperatura de la tierra, temperatura bajo tierra, humedad de la tierra, pH del agua, sales del agua, temperatura del agua, altura de planta y largo de raíz.

### 5.4 Datos y colecciones representados

- Lecturas instrumentales.
- Colegios, sensores, variables y dataloggers.
- Asociaciones entre sensores y variables educativas.
- Carteles educativos.
- Mediciones Hanna.
- Asignaciones de equipos Hanna.
- Mediciones de plantas.
- Campañas y rangos por variable.
- Historial de cambios de campañas.

### 5.5 Scripts técnicos disponibles

- Creación de índices para lecturas, campañas, Hanna y plantas.
- Inicialización de asociaciones de sensores.
- Migración de carteles educativos.
- Carga de rangos para campañas de lechuga.
- Diagnóstico de lecturas.
- Comprobación de humedad relativa.

### 5.6 Insumos faltantes del diseño físico

- Lista de materiales completa del módulo.
- Fabricante, modelo y número de serie de cada sensor y datalogger.
- Especificaciones de precisión, rango y frecuencia.
- Diagrama eléctrico y de cableado.
- Descripción técnica del enlace denominado Interlink.
- Alimentación eléctrica y respaldo.
- Plano del riego, estanques, tuberías y sombreo.
- Costos por prototipo y por establecimiento.
- Procedimientos de mantenimiento y reemplazo.

## 6 Insumos del prototipo de Huayquique

### 6.1 Disponibles o aportados

- Huayquique aparece como localidad soportada por el sistema.
- La ficha de divulgación lo identifica como piloto inicial.
- El software contempla campañas de lechuga, sensores, mediciones manuales, registros hídricos y visualización.

### 6.2 Faltantes

- Fecha de inicio y término de las pruebas.
- Plano y fotografías del prototipo de Huayquique.
- Configuración de sensores y números de serie.
- Bitácora de plantación y crecimiento de lechugas.
- Pruebas de conectores, cableado y comunicaciones.
- Disponibilidad y latencia del enlace.
- Registros de la base de datos y capturas de visualización.
- Criterios de aceptación y resultados por subsistema.
- Fallas detectadas y modificaciones realizadas antes del despliegue.

### 6.3 Producto recomendado

Construir una matriz de validación del prototipo:

| Subsistema | Prueba | Criterio | Resultado | Ajuste |
|---|---|---|---|---|
| Agrícola | Desarrollo de lechuga | Por definir | Por recopilar | Por recopilar |
| Sensores | Continuidad y plausibilidad | Por definir | Por recopilar | Por recopilar |
| Comunicación | Transmisión y recuperación | Por definir | Por recopilar | Por recopilar |
| Datos | Integridad y trazabilidad | Por definir | Por recopilar | Por recopilar |
| Interfaz | Correspondencia y consulta | Por definir | Por recopilar | Por recopilar |

## 7 Insumos del pilotaje en cinco establecimientos

### 7.1 Aportados

- Declaración del responsable de que la aplicación y los huertos se encuentran funcionando en cinco establecimientos.
- Identificación de los sitios: Colchane, Camiña, Huara, Pica y La Tirana.
- Fotografías de un módulo escolar operativo con estudiantes realizando actividades.

### 7.2 Evidencia que debe organizarse por sitio

- Acta o ficha de instalación.
- Fecha de montaje y puesta en operación.
- Fotografías generales y de componentes.
- Inventario de equipos y números de serie.
- Cultivo y fecha de plantación.
- Pruebas de sensores, comunicación y base de datos.
- Captura de datos en línea del mismo día de la validación.
- Responsable técnico y responsable escolar.
- Fallas, reparaciones y mantenimiento.
- Periodo de funcionamiento y cobertura de datos.

### 7.3 Producto recomendado

| Sitio | Instalación | Sensores | Comunicación | Datos en línea | Cultivo | Evidencia |
|---|---|---|---|---|---|---|
| Colchane | Por recopilar | Por recopilar | Por recopilar | Informado | Lechuga, por confirmar | Por organizar |
| Camiña | Por recopilar | Por recopilar | Por recopilar | Informado | Lechuga, por confirmar | Por organizar |
| Huara | Por recopilar | Por recopilar | Por recopilar | Informado | Lechuga, por confirmar | Por organizar |
| Pica | Por recopilar | Por recopilar | Por recopilar | Informado | Lechuga, por confirmar | Por organizar |
| La Tirana | Por recopilar | Visible parcialmente | Visible parcialmente | Informado | Lechuga visible | Fotografías disponibles |

## 8 Insumos de verificación técnica

### 8.1 Disponibles

- Trece archivos principales de pruebas automatizadas en `backend/tests/` más un flujo DOM y HTTP auxiliar.
- 166 funciones de prueba declaradas; la parametrización produce más casos ejecutados.
- Ejecución local del 7 de noviembre de 2026: 179 pruebas aprobadas, 4 fallidas y 1 omitida, total 184 casos.
- Pruebas de estructura de interfaces, integración educativa, carteles, asociaciones, campañas, API y administración.

### 8.2 Observaciones pendientes

- Cuatro discrepancias deben resolverse o explicarse: cancelación de campaña, edición histórica, expectativa estática de integración educativa y huella de un recurso visual.
- El flujo DOM y HTTP requiere una dependencia adicional y fue omitido.
- La documentación de asociaciones está desactualizada respecto del código.
- Las pruebas locales no sustituyen una verificación del despliegue de producción.

### 8.3 Faltantes

- Reporte versionado de pruebas de aceptación por establecimiento.
- Métricas de disponibilidad, latencia y completitud.
- Registros de interrupciones y recuperación.
- Auditoría de datos de producción.
- Evaluación técnica formal de accesibilidad.
- Pruebas documentadas en dispositivos y navegadores usados por las escuelas.

## 9 Insumos fotográficos

### 9.1 Conjunto disponible

Se recibieron 15 fotografías JPEG fechadas en sus nombres el 6 de noviembre de 2026. Muestran un módulo escolar con lechugas, riego, estanques, sombreo, instrumentación, estudiantes y actividades de medición y registro.

Archivos:

1. `WhatsApp Image 2026-11-06 at 14.17.42.jpeg`
2. `WhatsApp Image 2026-11-06 at 14.17.42 (1).jpeg`
3. `WhatsApp Image 2026-11-06 at 14.17.43.jpeg`
4. `WhatsApp Image 2026-11-06 at 14.17.43 (1).jpeg`
5. `WhatsApp Image 2026-11-06 at 14.17.43 (2).jpeg`
6. `WhatsApp Image 2026-11-06 at 14.17.43 (3).jpeg`
7. `WhatsApp Image 2026-11-06 at 14.17.44.jpeg`
8. `WhatsApp Image 2026-11-06 at 14.17.44 (1).jpeg`
9. `WhatsApp Image 2026-11-06 at 14.17.44 (2).jpeg`
10. `WhatsApp Image 2026-11-06 at 14.17.44 (3).jpeg`
11. `WhatsApp Image 2026-11-06 at 14.17.45.jpeg`
12. `WhatsApp Image 2026-11-06 at 14.17.45 (1).jpeg`
13. `WhatsApp Image 2026-11-06 at 14.17.45 (2).jpeg`
14. `WhatsApp Image 2026-11-06 at 14.17.46.jpeg`
15. `WhatsApp Image 2026-11-06 at 14.17.46 (1).jpeg`

Ubicación actual: `/Users/ceferinocastrocastro/Downloads/`.

### 9.2 Contenido observable

- Módulo con cama de cultivo y lechugas.
- Sistema de riego, estanques y tuberías.
- Mástil con protección para sensor ambiental.
- Sondas, cableado y componentes instalados.
- Medición de altura con cinta métrica.
- Extracción y observación de raíces.
- Pesaje de una planta o cosecha.
- Registro escrito en cuadernos o guías.
- Material educativo impreso.
- Participación de estudiantes y acompañamiento adulto.

### 9.3 Uso recomendado

- Figura general del módulo y la instrumentación.
- Secuencia de medición de altura, raíz y masa.
- Evidencia de una actividad escolar de observación y registro.

### 9.4 Información faltante

- Autor de cada fotografía.
- Establecimiento, fecha y actividad confirmados.
- Descripción de quiénes participan y cuál era el objetivo.
- Permisos para publicar imágenes identificables de menores.
- Autorización institucional para uso científico.
- Versiones anonimizadas cuando corresponda.

## 10 Insumos de capacitación y transferencia

### 10.1 Parciales

- Material impreso visible en las fotografías.
- Evidencia visual de actividades de medición y registro.
- Antecedente aportado de inauguración y capacitación de profesores.
- Interfaz en línea disponible como componente del proyecto.

### 10.2 Faltantes

- Programa y fecha de cada capacitación.
- Presentaciones, manuales y guías originales.
- Lista de participantes y roles.
- Duración y contenidos tratados.
- Instrumentos de evaluación o satisfacción.
- Registro de entrega y recepción del sistema.
- Procedimiento de soporte posterior.
- Evidencia de acceso de profesores a la interfaz.

## 11 Insumos de datos empíricos

No se localizaron en el repositorio exportaciones de lecturas, archivos Hanna de terreno, hojas de cálculo de crecimiento, bases anonimizadas ni conjuntos analíticos. El código representa su estructura, pero no permite calcular cobertura, disponibilidad, tendencias o resultados agronómicos.

Se requiere recopilar:

- exportación de lecturas por sitio y periodo;
- archivos Hanna originales y registros de importación;
- mediciones manuales de altura y raíz;
- campañas de lechuga y fechas;
- eventos de riego, mantenimiento y fallas;
- metadatos de sensores y calibraciones;
- diccionario de datos;
- reglas para datos faltantes, duplicados y sospechosos;
- conjunto anonimizador o agregado para publicación.

## 12 Insumos educativos y de accesibilidad

### 12.1 Disponibles o parciales

- Interfaz educativa con categorías de aire, planta, tierra, raíces y agua.
- Carteles educativos y catálogo visual.
- Históricos de 24 horas, 7 días y 30 días contemplados en la interfaz.
- Guía impresa visible en las fotografías.
- Pruebas estructurales y de visualización de la interfaz.

### 12.2 Faltantes

- Archivo fuente de las guías impresas observadas.
- Objetivos de aprendizaje y cursos asociados.
- Planificaciones o secuencias didácticas.
- Evaluación formal de accesibilidad.
- Pruebas con profesores o usuarios con necesidades diversas.
- Encuestas sobre versión anterior y versión actual.
- Requisitos docentes priorizados para la versión 3.
- Evaluación posterior de la versión 3.
- Evidencia de aprendizaje estudiantil.

Estos faltantes no impiden la primera publicación tecnológica, pero delimitan sus conclusiones.

## 13 Insumos institucionales, éticos y editoriales

### 13.1 Disponibles

- Identidad visual de LabAncestral, Universidad Arturo Prat y ANID.
- Reporte técnico preliminar en formatos Markdown, Word y PDF.
- Ficha de divulgación en PDF.
- Historial de versiones del software.

### 13.2 Faltantes

- Título oficial y código de adjudicación del proyecto.
- Autoría, afiliaciones y contribuciones CRediT.
- Declaración de financiamiento.
- Conflictos de interés.
- Dictamen o determinación ética aplicable.
- Consentimientos y asentimientos relacionados con estudiantes.
- Permisos de imagen y uso de nombres de establecimientos.
- Política de disponibilidad de código y datos.
- Licencia del software y de materiales gráficos.
- Revista objetivo y requisitos editoriales.

## 14 Insumos prioritarios para avanzar

### Prioridad 1 Evidencia imprescindible

1. Lista oficial de los cinco establecimientos, localidades y comunas.
2. Fechas y fichas de instalación, pilotaje y puesta en operación.
3. Inventario físico de sensores, dataloggers y números de serie por sitio.
4. Referencias de los trabajos científicos previos del equipo.
5. Exportación representativa de datos de Huayquique y de los cinco colegios.
6. Bitácoras o resultados de validación del prototipo.
7. Permisos para utilizar las fotografías de menores.

### Prioridad 2 Evidencia que fortalece resultados

1. Registros de disponibilidad, latencia, faltantes y fallas.
2. Capturas de la plataforma con datos reales por sitio.
3. Fotografías generales de los cinco módulos.
4. Archivos de capacitación y materiales impresos.
5. Registro de ajustes realizados entre Huayquique y el despliegue.
6. Costos, mantenimiento y responsables.

### Prioridad 3 Segunda publicación pedagógica

1. Encuesta comparativa a profesores sobre las versiones existentes.
2. Entrevistas y tareas de uso con profesores de 3.º y 4.º básico.
3. Matriz de requisitos para la versión 3.
4. Registro de cambios implementados.
5. Evaluación de la versión 3.
6. Estudio posterior con estudiantes.

## 15 Evaluación general

Los insumos disponibles permiten iniciar una publicación sobre arquitectura, implementación y despliegue tecnológico. El repositorio aporta una descripción reproducible del software y su lógica de datos; las fotografías aportan evidencia de un módulo físico y de actividades de medición escolar; y el responsable confirma la operación en cinco establecimientos.

Para convertir estos antecedentes en resultados científicos sólidos se requiere organizar evidencia por fase y sitio. Las carencias más importantes son los trabajos científicos previos, las fichas de instalación, el inventario físico, los datos exportados, las bitácoras de validación, los registros de capacitación y los permisos éticos y de imagen.
