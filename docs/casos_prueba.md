# Documentación de casos de prueba – ManteniSoft

## 1. Objetivo

Documentar catorce casos de prueba representativos del sistema ManteniSoft,
con el propósito de verificar el funcionamiento del registro de equipos,
la programación y finalización de mantenimientos, el módulo de seguimiento
y la configuración y representación interna de sus componentes.

Los casos incluyen pruebas de caja negra y caja blanca para evaluar tanto
el comportamiento observable como determinados elementos internos
de la aplicación.

## 2. Entorno de pruebas

- Aplicación: ManteniSoft.
- Framework: Flask.
- Lenguaje: Python 3.14.10.
- Base de datos de pruebas: SQLite en memoria.
- Herramienta: pytest.
- Cliente: Flask test_client.
- Archivo de pruebas: `tests/test_app.py`.

Cada prueba utiliza una base de datos independiente en memoria, preparada
mediante las fixtures `app` y `client`.

## 3. Plan formal de pruebas

### 3.1 Objetivo del plan

Establecer las actividades y criterios necesarios para verificar la calidad funcional y técnica de ManteniSoft, mediante pruebas de caja negra y caja blanca, así como pruebas automatizadas que permitan detectar errores y comprobar el comportamiento esperado de la aplicación.

### 3.2 Alcance

Las pruebas comprenden las siguientes funcionalidades y componentes:

- Registro y validación de equipos.
- Programación de mantenimientos.
- Finalización de mantenimientos.
- Consulta y filtrado de mantenimientos.
- Selección de configuraciones de desarrollo, pruebas y producción.
- Representación interna de los modelos Equipo y Mantenimiento.

No se incluyen pruebas de rendimiento, seguridad avanzada, concurrencia ni despliegue en producción.

### 3.3 Estrategia de pruebas

Se aplican dos técnicas principales:

**Pruebas de caja negra:** verifican el comportamiento observable de la aplicación mediante solicitudes HTTP GET y POST, sin depender de la implementación interna. Se utilizan para comprobar registros, validaciones, programación, finalización y seguimiento de mantenimientos.

**Pruebas de caja blanca:** verifican elementos internos específicos del código, como la selección de configuraciones de la aplicación y los métodos de representación de los modelos.

### 3.4 Herramientas utilizadas

- Python 3.14.10: lenguaje de programación.
- Flask: framework de desarrollo web.
- pytest: ejecución y organización de pruebas automatizadas.
- Flask test_client: simulación de solicitudes HTTP.
- SQLite en memoria: almacenamiento aislado para las pruebas.
- pytest-cov: medición de cobertura de código.
- GitHub Actions: ejecución automatizada de pruebas en el flujo de integración continua.

### 3.5 Criterios de aceptación

Se consideran satisfactorias las pruebas cuando:

- Las operaciones válidas producen las respuestas esperadas.
- Los datos obligatorios y formatos inválidos son rechazados correctamente.
- Los códigos duplicados y las referencias a equipos inexistentes son controlados.
- Los mantenimientos se muestran de acuerdo con su estado y fecha programada.
- Las configuraciones de pruebas y producción presentan los valores esperados.
- Los métodos de representación generan las cadenas definidas para cada modelo.
- Todas las pruebas automatizadas ejecutadas finalizan correctamente.
- La cobertura de sentencias cumple el umbral configurado del 100 %.

### 3.6 Condiciones de ejecución

Las pruebas se ejecutan en un entorno aislado mediante una base de datos SQLite en memoria. Cada caso utiliza las fixtures de preparación y limpieza definidas en `tests/test_app.py`, evitando que los datos de una prueba afecten a otra.

Los resultados se verifican mediante aserciones automatizadas. La ejecución completa también genera un informe de cobertura para identificar las sentencias del código que fueron ejecutadas durante las pruebas.

## 4. Casos de prueba

### CP-01: Registro correcto de un equipo

- Función automatizada: `test_registrar_equipo`.
- Tipo: Caja negra.
- Objetivo: comprobar que el sistema registre un equipo cuando se proporcionan
  todos los datos obligatorios.
- Datos de entrada:
  - Código: EQ-001.
  - Nombre: Bomba principal.
  - Área: Planta.
  - Fecha del último mantenimiento: 2026-10-15.
- Procedimiento:
  1. Enviar una solicitud POST a `/equipos`.
  2. Proporcionar los datos del equipo.
  3. Seguir la redirección y revisar la respuesta.
- Resultado esperado: respuesta HTTP 200 y presencia del código EQ-001
  en la página.
- Resultado obtenido: satisfactorio; la prueba verifica el código EQ-001
  en la respuesta.
- Estado: APROBADO.

### CP-02: Registro de equipo con campos vacíos

- Función automatizada: `test_registrar_equipo_campos_vacios`.
- Tipo: Caja negra.
- Objetivo: comprobar que el sistema impida registrar un equipo cuando
  falta un dato obligatorio.
- Datos de entrada:
  - Código: vacío.
  - Nombre: Bomba principal.
  - Área: Planta.
  - Fecha: 2026-10-15.
- Procedimiento:
  1. Enviar una solicitud POST a `/equipos`.
  2. Dejar vacío el campo código.
  3. Revisar el mensaje mostrado por la aplicación.
- Resultado esperado: mostrar el mensaje
  "Todos los campos son obligatorios."
- Resultado obtenido: satisfactorio; la prueba comprueba la presencia
  del mensaje de validación.
- Estado: APROBADO.

### CP-03: Registro de un código de equipo duplicado

- Función automatizada: `test_registrar_equipo_codigo_duplicado`.
- Tipo: Caja negra.
- Objetivo: verificar que el sistema no permita registrar dos equipos
  con el mismo código.
- Datos de entrada:
  - Primer equipo: EQ-001, Bomba principal.
  - Segundo equipo: EQ-001, Bomba secundaria.
- Procedimiento:
  1. Registrar el primer equipo.
  2. Intentar registrar otro equipo utilizando el mismo código.
  3. Revisar el mensaje de respuesta.
- Resultado esperado: mostrar el mensaje
  "Ya existe un equipo con ese código."
- Resultado obtenido: satisfactorio; la prueba comprueba el mensaje
  de duplicidad.
- Estado: APROBADO.

### CP-04: Programación correcta de un mantenimiento

- Función automatizada: `test_programar_mantenimiento`.
- Tipo: Caja negra.
- Objetivo: comprobar que se pueda programar un mantenimiento para
  un equipo previamente registrado.
- Datos de entrada:
  - Equipo: EQ-001.
  - Fecha programada: 2026-11-15.
  - Descripción: Inspeccion preventiva.
- Procedimiento:
  1. Registrar un equipo de prueba.
  2. Obtener su identificador.
  3. Enviar una solicitud POST a `/mantenimientos`.
  4. Revisar la respuesta.
- Resultado esperado: respuesta HTTP 200 y presencia de la descripción
  "Inspeccion preventiva".
- Resultado obtenido: satisfactorio; la prueba verifica que la descripción
  aparezca en la respuesta.
- Estado: APROBADO.

### CP-05: Programación de mantenimiento con fecha inválida

- Función automatizada: `test_programar_mantenimiento_fecha_invalida`.
- Tipo: Caja negra.
- Objetivo: verificar que el sistema valide el formato de la fecha
  antes de registrar un mantenimiento.
- Datos de entrada:
  - Equipo: EQ-001.
  - Fecha programada: fecha-invalida.
  - Descripción: Inspección preventiva.
- Procedimiento:
  1. Registrar un equipo de prueba.
  2. Obtener su identificador.
  3. Enviar una solicitud POST a `/mantenimientos` con una fecha inválida.
  4. Revisar el mensaje de respuesta.
- Resultado esperado: mostrar el mensaje
  "La fecha ingresada no es válida."
- Resultado obtenido: satisfactorio; la prueba comprueba la presencia
  del mensaje de validación.
- Estado: APROBADO.

### CP-06: Finalización de un mantenimiento

- Función automatizada: `test_completar_mantenimiento`.
- Tipo: Caja negra.
- Objetivo: comprobar que un mantenimiento pendiente pueda cambiar
  al estado Completado.
- Datos de entrada:
  - Equipo: EQ-001.
  - Fecha programada: 2026-11-15.
  - Descripción: Cambio de filtros.
  - Estado inicial: Pendiente.
- Procedimiento:
  1. Registrar un equipo de prueba.
  2. Crear un mantenimiento pendiente.
  3. Enviar una solicitud POST a la ruta de finalización del mantenimiento.
  4. Revisar la respuesta.
- Resultado esperado: respuesta HTTP 200 y presencia del estado
  "Completado".
- Resultado obtenido: satisfactorio; la prueba comprueba que el estado
  Completado aparezca en la respuesta.
- Estado: APROBADO.

### CP-07: Visualización de todos los mantenimientos

- Función automatizada: `test_seguimiento_muestra_todos`.
- Tipo: Caja negra.
- Objetivo: verificar que el módulo de seguimiento muestre los registros
  cuando se selecciona el filtro Todos.
- Datos de entrada:
  - Dos mantenimientos pendientes con fechas anteriores al día actual.
  - Un mantenimiento pendiente con fecha posterior al día actual.
  - Un mantenimiento con estado Completado.
  - Filtro: Todos.
- Procedimiento:
  1. Crear los registros de prueba.
  2. Consultar `/seguimiento?estado=Todos`.
  3. Verificar la presencia de las cuatro descripciones.
- Resultado esperado: mostrar los mantenimientos vencidos, pendientes
  y completados.
- Resultado obtenido: satisfactorio; la prueba comprueba que las cuatro
  descripciones estén presentes.
- Estado: APROBADO.

### CP-08: Filtrado de mantenimientos vencidos

- Función automatizada: `test_seguimiento_filtra_vencidos`.
- Tipo: Caja negra.
- Objetivo: comprobar que el filtro Vencido muestre únicamente los
  mantenimientos pendientes cuya fecha programada sea anterior al día actual.
- Datos de entrada:
  - Dos mantenimientos pendientes con fechas anteriores al día actual.
  - Un mantenimiento pendiente con fecha posterior al día actual.
  - Un mantenimiento con estado Completado.
  - Filtro: Vencido.
- Procedimiento:
  1. Crear los registros de prueba.
  2. Consultar `/seguimiento?estado=Vencido`.
  3. Comprobar qué descripciones aparecen y cuáles quedan excluidas.
- Resultado esperado: mostrar los dos mantenimientos vencidos y excluir
  el pendiente futuro y el completado.
- Resultado obtenido: satisfactorio; la prueba verifica la presencia de
  los dos registros vencidos y la ausencia de los otros dos.
- Estado: APROBADO.

### CP-09: Verificar configuración del entorno de pruebas

- **Tipo:** Caja blanca.
- **Prueba automatizada:** `test_configuracion_testing`.
- **Descripción:** Verificar que la aplicación seleccione correctamente la configuración de pruebas cuando la variable `FLASK_ENVIRONMENT` tiene el valor `testing`.
- **Entrada:** Variable de entorno `FLASK_ENVIRONMENT=testing`.
- **Resultado esperado:** La propiedad interna `app.config['TESTING']` debe ser `True`.
- **Resultado obtenido:** La prueba verificó que `TESTING` es `True`.
- **Estado:** Aprobado.

### CP-10: Verificar configuración del entorno de producción

- **Tipo:** Caja blanca.
- **Prueba automatizada:** `test_configuracion_produccion`.
- **Descripción:** Comprobar que la aplicación cargue la configuración de producción.
- **Entrada:** Variable de entorno `FLASK_ENVIRONMENT=production`.
- **Resultado esperado:** `DEBUG` debe ser `False` y `TESTING` debe ser `False`.
- **Resultado obtenido:** La prueba verificó ambas propiedades.
- **Estado:** Aprobado.

### CP-11: Verificar representación del modelo Equipo

- **Tipo:** Caja blanca.
- **Prueba automatizada:** `test_representacion_equipo`.
- **Descripción:** Comprobar directamente el método `__repr__()` del modelo Equipo.
- **Entrada:** Equipo con código `EQ-TEST` y nombre `Bomba de prueba`.
- **Resultado esperado:** `<Equipo EQ-TEST: Bomba de prueba>`.
- **Resultado obtenido:** La representación generada coincidió con el resultado esperado.
- **Estado:** Aprobado.

### CP-12: Verificar representación del modelo Mantenimiento

- **Tipo:** Caja blanca.
- **Prueba automatizada:** `test_representacion_mantenimiento`.
- **Descripción:** Comprobar directamente el método `__repr__()` del modelo Mantenimiento.
- **Entrada:** Mantenimiento con identificador `1` y estado `Pendiente`.
- **Resultado esperado:** `<Mantenimiento 1: Pendiente>`.
- **Resultado obtenido:** La representación generada coincidió con el resultado esperado.
- **Estado:** Aprobado.

### CP-13: Programación con descripción compuesta por espacios

- **Tipo:** Caja negra.
- **Prueba automatizada:** `test_programar_mantenimiento_descripcion_solo_espacios`.
- **Descripción:** Verificar que el sistema rechace una descripción que contiene únicamente espacios en blanco.
- **Datos de entrada:**
  - Equipo: identificador 1.
  - Fecha programada: 2026-12-15.
  - Descripción: cinco espacios en blanco.
- **Resultado esperado:** Mostrar el mensaje "Todos los campos son obligatorios." y no registrar el mantenimiento.
- **Resultado obtenido:** La prueba automatizada fue aprobada y verificó el mensaje de validación.
- **Estado:** APROBADO.

### CP-14: Programación con identificador de equipo no numérico

- **Tipo:** Caja negra.
- **Prueba automatizada:** `test_programar_mantenimiento_equipo_id_no_numerico`.
- **Descripción:** Comprobar que el sistema rechace un identificador de equipo que no pueda convertirse a entero.
- **Datos de entrada:**
  - Equipo: ABC.
  - Fecha programada: 2026-12-15.
  - Descripción: Inspección preventiva.
- **Resultado esperado:** Mostrar el mensaje "Todos los campos son obligatorios." y no registrar el mantenimiento.
- **Resultado obtenido:** La prueba automatizada fue aprobada y verificó el mensaje de validación.
- **Estado:** APROBADO.

## 5. Resumen de resultados

| Indicador | Resultado |
|---|---:|
| Casos documentados | 14 |
| Casos de caja negra | 10 |
| Casos de caja blanca | 4 |
| Casos aprobados | 14 |
| Casos fallidos | 0 |
| Porcentaje de aprobación documentado | 100 % |
| Pruebas automatizadas existentes | 25 |
| Pruebas aprobadas en la última ejecución registrada | 25 |
| Cobertura de sentencias | 100 % (131/131) |

Los catorce casos documentados corresponden a pruebas automatizadas existentes
en `tests/test_app.py`. Los diez primeros evalúan el comportamiento observable
del sistema mediante solicitudes HTTP. Los cuatro restantes verifican
elementos internos de configuración y representación de los modelos.

En la última ejecución completa reportada se obtuvieron 25 pruebas aprobadas,
con 131 de 131 sentencias cubiertas (100 % de cobertura de sentencias).

## 6. Observaciones

- Las pruebas utilizan una base de datos SQLite en memoria para evitar
  modificar los datos de desarrollo.
- Los casos de seguimiento utilizan fechas relativas al día de ejecución.
- La cobertura del 100 % corresponde a cobertura de sentencias, no
  necesariamente a cobertura de ramas.
- Los resultados documentados corresponden a las aserciones implementadas
  en las pruebas automatizadas.

## 7. Análisis de resultados y recomendaciones de mejora
### Análisis de los catorce casos de prueba
Los catorce casos de prueba documentados obtuvieron resultados satisfactorios. Estos forman parte de un conjunto de 25 pruebas automatizadas, todas aprobadas en la última ejecución registrada. Asimismo, el proyecto alcanzó una cobertura del 100 % de sentencias, equivalente a 131 de 131 sentencias ejecutadas.
Los casos CP-01 a CP-08, CP-13 y CP-14 corresponden a pruebas de caja negra, mientras que CP-09 a CP-12 corresponden a pruebas de caja blanca. Estas últimas permiten verificar aspectos internos de la configuración y representación de los modelos.

- CP-01: Se verificó el registro correcto de un equipo con todos los datos obligatorios.
- CP-02: Se comprobó que el sistema muestra un mensaje de validación cuando existen campos vacíos.
- CP-03: Se verificó que el sistema detecta códigos de equipos duplicados.
- CP-04: Se comprobó la programación correcta de un mantenimiento para un equipo registrado.
- CP-05: Se verificó que el sistema identifica fechas con formato inválido.
- CP-06: Se comprobó el cambio de estado de un mantenimiento de Pendiente a Completado.
- CP-07: Se verificó que el módulo de seguimiento muestra todos los mantenimientos registrados.
- CP-08: Se comprobó que el filtro Vencido muestra únicamente los mantenimientos pendientes con fechas anteriores a la actual.
- CP-13: Se comprobó que el sistema rechaza una descripción compuesta únicamente por espacios en blanco al programar un mantenimiento.
- CP-14: Se verificó que el sistema rechaza un identificador de equipo no numérico al programar un mantenimiento.
- CP-09: Se comprobó que la aplicación selecciona correctamente la configuración del entorno de pruebas.
- CP-10: Se verificó que la configuración de producción mantiene desactivados los modos DEBUG y TESTING.
- CP-11: Se comprobó que el método `__repr__()` del modelo Equipo genera la representación esperada.
- CP-12: Se verificó que el método `__repr__()` del modelo Mantenimiento genera la representación esperada.

Los resultados indican que las funcionalidades evaluadas cumplen con el comportamiento esperado en los escenarios definidos.

### Identificación de las funcionalidades críticas
Se identificaron cuatro funcionalidades críticas para el funcionamiento del sistema:
- Registro de equipos: permite almacenar los equipos y evita registros incompletos o duplicados.
- Programación de mantenimientos: permite organizar las actividades de mantenimiento y validar las fechas ingresadas.
- Finalización de mantenimientos: permite actualizar el estado de las actividades realizadas.
- Seguimiento de mantenimientos: permite consultar los registros e identificar los mantenimientos vencidos.

Estas funcionalidades son esenciales porque permiten mantener un control adecuado de los equipos y sus actividades de mantenimiento.

### Limitaciones de las pruebas actuales
Aunque los catorce casos fueron aprobados, las pruebas presentan algunas limitaciones:
- No se evalúa la edición o eliminación de equipos y mantenimientos.
- No se comprueba el comportamiento del sistema ante solicitudes simultáneas.
- No se realizan pruebas de rendimiento con grandes cantidades de registros.
- No se evalúan aspectos de seguridad, como el acceso no autorizado.
- No se comprueba el comportamiento ante fallos de conexión o errores de base de datos.

Por lo tanto, los resultados satisfactorios no garantizan que el sistema esté libre de errores en escenarios diferentes a los evaluados.

### Recomendaciones de mejora para futuras versiones
Se recomienda implementar las siguientes mejoras:
- Ampliar los casos de prueba: incluir escenarios de edición, eliminación y validación de datos adicionales.
- Incorporar pruebas de seguridad: verificar que únicamente los usuarios autorizados puedan modificar información.
- Realizar pruebas de rendimiento: evaluar el funcionamiento del sistema con un mayor volumen de equipos y mantenimientos.
- Mejorar el manejo de errores: comprobar las respuestas ante fallos de conexión, base de datos y solicitudes incorrectas.
- Fortalecer la automatización: ampliar el proceso actual de integración continua mediante GitHub Actions y evaluar la incorporación de despliegue automatizado en futuras versiones.

Estas mejoras permitirán aumentar la cobertura de pruebas, detectar errores oportunamente y mejorar la confiabilidad del sistema en futuras versiones.