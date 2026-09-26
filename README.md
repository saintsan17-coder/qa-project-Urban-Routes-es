# Urban Routes — Automatización de pruebas

##  descripción del proyecto 

El proyecto de automatización de pruebas UI fue desarrollado con Python y Selenium WebDriver para validar el flujo principal de solicitud de un taxi en Urban Routes. Las pruebas comprueban de forma independiente diferentes funcionalidades de la aplicación, como la selección de tarifa, confirmación telefónica, método de pago, opciones adicionales del viaje y solicitud final del taxi. de acuerdo con los requisitos establecidos para el proyecto.

El flujo automatizado contempla las siguientes acciones:

- Establecer la ruta de origen y destino.
- Solicitar un taxi.
- Seleccionar la tarifa Comfort.
- Introducir el número de teléfono.
- Obtener y utilizar el código SMS de confirmación automáticamente.
- Confirmar el número de teléfono.
- Seleccionar el método de pago.
- Agregar una tarjeta bancaria.
- Introducir el código CVV.
- Escribir un mensaje para el conductor.
- Seleccionar una manta.
- Seleccionar dos helados.
- Solicitar el taxi.
- Esperar el modal de búsqueda del taxi.
- Validar la información mostrada en el modal.
- Comprobar, de manera opcional, la información del conductor.

## Tecnologías utilizadas

Durante el desarrollo del proyecto se utilizaron las siguientes tecnologías y herramientas:

- **Python** — Lenguaje utilizado para desarrollar las pruebas automatizadas.
- **Selenium WebDriver** — Automatización de la interacción con el navegador.
- **PyCharm** — Entorno de desarrollo utilizado para escribir, ejecutar y depurar el código.
- **Google Chrome** — Navegador utilizado para ejecutar las pruebas.
- **ChromeDriver** — Permite la comunicación entre Selenium y Google Chrome.
- **Chrome DevTools** — Utilizado para inspeccionar la estructura HTML de la aplicación e identificar los localizadores de los elementos.
- **ADB (Android Debug Bridge)** — Utilizado como apoyo para realizar pruebas e inspección desde un dispositivo móvil.
- **Linux** — Utilizado como entorno de apoyo durante el proceso de pruebas y configuración.
- **Git y GitHub** — Utilizados para administrar y almacenar el código del proyecto.

## Técnicas de automatización

Durante el desarrollo de las pruebas se utilizaron diferentes estrategias para localizar los elementos de la aplicación.

La técnica utilizada dependió de las características de cada elemento y de la información disponible en DevTools.

### Localizador por ID

Cuando un elemento contaba con un identificador único, se utilizó `By.ID`.

```python
driver.find_element(By.ID, "phone")
```

Por ejemplo:

```python
phone_field = (By.ID, "phone")
```

Este método permite localizar directamente un elemento mediante su atributo `id`.

### CSS Selector

También se utilizaron selectores CSS para localizar elementos mediante su etiqueta, clase o estructura.

Ejemplo:

```python
driver_info = (
    By.CSS_SELECTOR,
    "div.order-header-title"
)
```

Este localizador permite encontrar un elemento `div` que contiene la clase correspondiente a la información mostrada.

### XPath

XPath se utilizó principalmente cuando fue necesario localizar elementos mediante su texto, atributos o estructura.

Ejemplo:

```python
(By.XPATH, "//button[contains(., 'Pedir un taxi')]")
```

Este selector permite localizar un botón que contiene el texto `"Pedir un taxi"`.

### XPath combinado con clase y texto

Cuando fue necesario realizar una búsqueda más específica, se combinaron diferentes condiciones.

Ejemplo:

```python
(
    By.XPATH,
    "//div[contains(@class, 'tcard-title') and normalize-space()='Comfort']"
)
```

En este caso se combinan:

- La clase del elemento.
- El texto visible.
- `normalize-space()` para evitar problemas ocasionados por espacios adicionales.

## Identificación de localizadores

Antes de implementar los localizadores en Selenium, los elementos de la aplicación fueron inspeccionados utilizando Chrome DevTools.

El procedimiento general fue:

1. Abrir Urban Routes.
2. Abrir Chrome DevTools.
3. Inspeccionar el elemento que se desea automatizar.
4. Identificar sus atributos HTML.
5. Determinar el localizador más adecuado.
6. Probar el localizador.
7. Integrarlo dentro de la clase `UrbanRoutesPage`.
8. Utilizarlo posteriormente dentro de las pruebas automatizadas.

La selección del localizador dependió de la estructura HTML de cada elemento.

## assert

Los `assert` se utilizaron para validar que las acciones realizadas por Selenium produjeran el resultado esperado.

Entre las comprobaciones realizadas se encuentran:

- Verificar que las direcciones de origen y destino fueran ingresadas correctamente.
- Comprobar que la tarifa Comfort estuviera disponible y seleccionada.
- Verificar el cierre del modal de confirmación del teléfono.
- Comprobar que la tarjeta fuera seleccionada correctamente.
- Validar el mensaje mostrado cuando se supera la longitud permitida.
- Comprobar que la opción de manta y pañuelos quedara seleccionada.
- Verificar que el contador de helados mostrara dos elementos.
- Validar la información mostrada al solicitar el taxi.

## Configuración del ChromeDriver

Uno de los primeros problemas encontrados durante el desarrollo fue la compatibilidad entre la versión instalada de Google Chrome y Selenium/ChromeDriver.

Para solucionar este problema se utilizó Chrome for Testing, desde donde se descargó la versión correspondiente de ChromeDriver.

Fuente utilizada:

[https://googlechromelabs.github.io/chrome-for-testing/](https://googlechromelabs.github.io/chrome-for-testing/)

Después de descargar el archivo `chromedriver-win64`, se extrajo `chromedriver.exe` y se colocó dentro del directorio del proyecto:

```text
projects/
└── qa-project-Urban-Routes-es/
    ├── chromedriver.exe
    ├── data.py
    ├── main.py
    └── README.md
```

Esto permitió establecer correctamente la comunicación entre:

**PyCharm → Selenium → ChromeDriver → Google Chrome → Urban Routes**

En el código se configuró el servicio de ChromeDriver mediante Selenium:

```python
from selenium.webdriver.chrome.service import Service

service = Service("./chromedriver.exe")
driver = webdriver.Chrome(service=service)
```

## Datos de prueba

Los datos utilizados durante las pruebas se almacenaron en el archivo:

```text
data.py
```

Esto permite mantener separados los datos de prueba de la lógica de automatización.

Los valores definidos en `data.py` se utilizan para comprobar, entre otros datos:

- Dirección de origen.
- Dirección de destino.
- Número telefónico.
- Datos de tarjeta.
- Código CVV.
- Mensaje para el conductor.

La automatización utiliza estos datos para comprobar que la aplicación los procesa correctamente.

### Consideración sobre el número telefónico

Durante las pruebas se identificó que el campo de número telefónico de Urban Routes no permite introducir espacios.

Inicialmente, el número telefónico almacenado en `data.py` contenía espacios, lo que provocaba que la prueba no pudiera continuar con el flujo de automatización.

Para solucionar este problema, fue necesario eliminar los espacios del número telefónico en `data.py`.

Después de realizar este ajuste, Selenium pudo introducir correctamente el número en el campo correspondiente y la prueba pudo continuar con el resto del flujo automatizado.

## Reproducción de las pruebas

Para ejecutar las pruebas es necesario contar previamente con:

- Python instalado.
- PyCharm u otro IDE.
- Google Chrome.
- ChromeDriver compatible con la versión de Chrome.
- Selenium instalado.
- El proyecto Urban Routes.
- El servidor de Urban Routes activo.

### Abrir el proyecto

Abrir en PyCharm el proyecto:

```text
qa-project-Urban-Routes-es
```

### Configurar el servidor

Reiniciar el servidor de Urban Routes proporcionado por TripleTen.

Una vez iniciado, copiar la URL generada por el servidor.

Ejemplo:

```python
urban_routes_url = "https://cnt-36623fa5-923e-4cea-8c0e-a506fa24471a.containerhub.tripleten-services.com?lng=es"
```

La URL debe actualizarse en `data.py` cada vez que sea necesario según el servidor proporcionado.

### Verificar los datos

Revisar que los datos de prueba de `data.py` sean correctos.

### Verificar ChromeDriver

Comprobar que `chromedriver.exe` se encuentre en la ubicación configurada en el proyecto.

### Ejecutar las pruebas

Desde PyCharm se puede ejecutar el archivo de pruebas mediante `pytest`.

También puede ejecutarse desde la terminal:

```bash
pytest main.py
```

Si la configuración es correcta, Selenium abrirá Google Chrome y comenzará a ejecutar automáticamente el flujo definido en las pruebas.

## Flujo general de automatización

```text
Inicio
   ↓
Configurar ruta
   ↓
Pedir taxi
   ↓
Seleccionar Comfort
   ↓
Introducir teléfono
   ↓
Obtener código SMS
   ↓
Confirmar teléfono
   ↓
Seleccionar método de pago
   ↓
Agregar tarjeta
   ↓
Introducir CVV
   ↓
Mensaje para conductor
   ↓
Seleccionar manta
   ↓
Seleccionar 2 helados
   ↓
Pedir taxi
   ↓
Esperar modal de búsqueda
   ↓
Validar información del conductor
   ↓
Fin
```

## Estructura principal del proyecto

Una estructura aproximada del proyecto es:

```text
qa-project-Urban-Routes-es/
│
├── chromedriver.exe
├── data.py
├── main.py
├── README.md
└── ...
```

### `main.py`

Contiene la lógica principal de las pruebas automatizadas, los localizadores y las acciones realizadas mediante Selenium.

### `data.py`

Contiene los datos utilizados durante las pruebas.

### `chromedriver.exe`

Permite establecer la comunicación entre Selenium y Google Chrome.

### `README.md`

Contiene la documentación del proyecto, las tecnologías utilizadas, las técnicas de automatización y las instrucciones para ejecutar las pruebas.

## Resultado

El proyecto permitió automatizar el flujo principal de solicitud de un taxi en Urban Routes y practicar diferentes técnicas de automatización utilizando Selenium.

Durante el desarrollo también se resolvieron problemas relacionados con:

- Compatibilidad entre Chrome y ChromeDriver.
- Identificación de elementos mediante DevTools.
- Selección de localizadores adecuados.
- Interacción con elementos dinámicos.
- Esperas explícitas.
- Modales.
- Confirmación mediante código SMS.
- Formularios de pago.
- Interacción con elementos de la interfaz.
- Ejecución y depuración de pruebas con PyCharm y pytest.
- Validación y corrección de los datos utilizados durante la automatización.

Este proyecto permitió aplicar conocimientos de Python, Selenium, automatización web, DevTools, pruebas funcionales y gestión de código con Git/GitHub en un escenario práctico.
