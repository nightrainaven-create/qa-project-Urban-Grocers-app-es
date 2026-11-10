# Proyecto Urban Grocers 
# Urban Grocers API – Pruebas automatizadas

## Descripción del proyecto

Este proyecto contiene pruebas automatizadas de API para la aplicación Urban Grocers.

El objetivo es verificar el funcionamiento del endpoint encargado de crear kits de productos y validar el parámetro `name` de acuerdo con los requisitos establecidos.

La suite de pruebas contempla escenarios positivos y negativos, incluyendo restricciones de longitud, caracteres especiales, espacios, valores vacíos, parámetros ausentes y tipos de datos incorrectos.

## Tecnologías y herramientas

- **Python 3:** lenguaje utilizado para desarrollar las pruebas automatizadas.
- **Pytest:** framework utilizado para organizar y ejecutar los casos de prueba.
- **Requests:** biblioteca utilizada para enviar solicitudes HTTP a la API.
- **Git:** sistema de control de versiones.

## Estructura del proyecto

El proyecto contiene los siguientes archivos:

| Archivo | Descripción |
|---|---|
| `configuration.py` | Almacena la URL base del servidor y las rutas de los endpoints. |
| `data.py` | Contiene los encabezados HTTP y los datos necesarios para realizar las solicitudes. |
| `sender_stand_request.py` | Gestiona el envío de solicitudes HTTP a la API. |
| `create_kit_name_kit_test.py` | Contiene las pruebas automatizadas para validar el parámetro `name`. |
| `README.md` | Contiene la documentación del proyecto. |
| `.gitignore` | Especifica los archivos y directorios que deben excluirse del control de versiones. |

## Endpoints de la API

El proyecto interactúa con los siguientes endpoints:

| Método HTTP | Endpoint | Descripción |
|---|---|---|
| POST | `/api/v1/users` | Crea un nuevo usuario y permite obtener un token de autenticación. |
| POST | `/api/v1/kits` | Crea un kit de productos utilizando el token de autenticación. |

La URL base del servidor y las rutas de los endpoints se encuentran configuradas en `configuration.py`.

## Escenarios de prueba

La suite de pruebas contempla nueve escenarios para validar el parámetro `name`:

1. Nombre con la longitud mínima permitida (1 carácter).
2. Nombre con 511 caracteres.
3. Nombre vacío.
4. Nombre con 512 caracteres.
5. Nombre que contiene caracteres especiales.
6. Nombre que contiene espacios.
7. Nombre compuesto por números.
8. Solicitud sin el parámetro `name`.
9. Solicitud con un tipo de dato incorrecto (número entero en lugar de una cadena de texto).

## Flujo de autenticación y solicitudes

El proceso de automatización sigue estos pasos:

1. Crear un usuario mediante el endpoint `/api/v1/users`.
2. Obtener el token de autenticación (`authToken`).
3. Construir el cuerpo de la solicitud con los datos de prueba.
4. Enviar una solicitud POST al endpoint `/api/v1/kits`.
5. Validar el código de respuesta HTTP.
6. Comprobar que el nombre del kit recibido coincida con el enviado cuando la solicitud sea exitosa.

## Códigos de respuesta HTTP

| Código | Descripción |
|---|---|
| `201 Created` | El kit se ha creado correctamente. |
| `400 Bad Request` | La solicitud contiene datos no válidos. |

Los resultados de las pruebas se evalúan de acuerdo con los comportamientos definidos en la lista de comprobación. Los casos que presenten discrepancias entre el resultado esperado y el obtenido deben analizarse para identificar posibles defectos o diferencias en la respuesta de la API.

## Consideraciones adicionales

- Cada prueba crea un usuario nuevo para obtener un token de autenticación.
- La URL base puede actualizarse en `configuration.py` cuando cambie el entorno de pruebas.
- Los datos utilizados en las solicitudes pueden modificarse desde `data.py`.
- Las funciones de comprobación permiten validar tanto respuestas exitosas como respuestas de error.
