Urban Routes — Automatización de pruebas

Descripción del proyecto


Las pruebas automatizadas verifican que los datos proporcionados en data.py sean ingresados correctamente y que el flujo de solicitud cumpla con los requisitos establecidos para el proyecto.

El flujo automatizado contempla las siguientes acciones:

Establecer la ruta de origen y destino.

Solicitar un taxi.

Seleccionar la tarifa Comfort.

Introducir el número de teléfono.

Obtener y utilizar el código SMS de confirmación automáticamente.

Confirmar el número de teléfono.

Seleccionar el método de pago.

Agregar una tarjeta bancaria.

Introducir el código CVV.

Escribir un mensaje para el conductor.

Seleccionar una manta.

Seleccionar dos helados.

Solicitar el taxi.

Esperar el modal de búsqueda del taxi.

Validar la información mostrada en el modal.

Comprobar, de manera opcional, la información del conductor.

Tecnologías utilizadas

Durante el desarrollo del proyecto se utilizaron las siguientes tecnologías y herramientas:

Python — Lenguaje utilizado para desarrollar las pruebas automatizadas.

Selenium WebDriver — Automatización de la interacción con el navegador.

PyCharm — Entorno de desarrollo utilizado para escribir, ejecutar y depurar el código.

Google Chrome — Navegador utilizado para ejecutar las pruebas.

ChromeDriver — Permite la comunicación entre Selenium y Google Chrome.

Chrome DevTools — Utilizado para inspeccionar la estructura HTML de la aplicación e identificar los localizadores de los elementos.

ADB (Android Debug Bridge) — Utilizado como apoyo para realizar pruebas e inspección desde un dispositivo móvil.

Linux — Utilizado como entorno de apoyo durante el proceso de pruebas y configuración.

Git y GitHub — Utilizados para administrar y almacenar el código del proyecto.

Técnicas de automatización

Durante el desarrollo de las pruebas se utilizaron diferentes estrategias para localizar los elementos de la aplicación.

La técnica utilizada dependió de las características de cada elemento y de la información disponible en DevTools.

Localizador por ID

Cuando un elemento contaba con un identificador único, se utilizó By.ID.

driver.find_element(By.ID, "phone")

Por ejemplo:

phone_field = (By.ID, "phone")

Este método permite localizar directamente un elemento mediante su atributo id.

CSS Selector

También se utilizaron selectores CSS para localizar elementos mediante su etiqueta, clase o estructura.

Ejemplo:

driver_info = (
    By.CSS_SELECTOR,
    "div.order-header-title"
)

Este localizador permite encontrar un elemento div que contiene la clase correspondiente a la información mostrada.

XPath

XPath se utilizó principalmente cuando fue necesario localizar elementos mediante su texto, atributos o estructura.

Ejemplo:

(By.XPATH, "//button[contains(., 'Pedir un taxi')]")

Este selector permite localizar un botón que contiene el texto "Pedir un taxi".

XPath combinado con clase y texto

Cuando fue necesario realizar una búsqueda más específica, se combinaron diferentes condiciones.

Ejemplo:

(
    By.XPATH,
    "//div[contains(@class, 'tcard-title') and normalize-space()='Comfort']"
)

En este caso se combinan:

La clase del elemento.

El texto visible.

normalize-space() para evitar problemas ocasionados por espacios adicionales.

Identificación de localizadores

Antes de implementar los localizadores en Selenium, los elementos de la aplicación fueron inspeccionados utilizando Chrome DevTools.

El procedimiento general fue:

Abrir Urban Routes.

Abrir Chrome DevTools.

Inspeccionar el elemento que se desea automatizar.

Identificar sus atributos HTML.

Determinar el localizador más adecuado.

Probar el localizador.

Integrarlo dentro de la clase UrbanRoutesPage.

Utilizarlo posteriormente dentro de las pruebas automatizadas.

La selección del localizador dependió de la estructura HTML de cada elemento.

Configuración del ChromeDriver

Uno de los primeros problemas encontrados durante el desarrollo fue la compatibilidad entre la versión instalada de Google Chrome y Selenium/ChromeDriver.

Para solucionar este problema se utilizó Chrome for Testing, desde donde se descargó la versión correspondiente de ChromeDriver.

Fuente utilizada:

https://googlechromelabs.github.io/chrome-for-testing/

Después de descargar el archivo chromedriver-win64, se extrajo chromedriver.exe y se colocó dentro del directorio del proyecto:

projects/
└── qa-project-Urban-Routes-es/
    ├── chromedriver.exe
    ├── data.py
    ├── main.py
    └── ...

Esto permitió establecer correctamente la comunicación entre:

PyCharm → Selenium → ChromeDriver → Google Chrome → Urban Routes

En el código se configuró el servicio de ChromeDriver mediante Selenium:

from selenium.webdriver.chrome.service import Service

service = Service("./chromedriver.exe")
driver = webdriver.Chrome(service=service)

Datos de prueba

Los datos utilizados durante las pruebas se almacenaron en el archivo:

data.py

Esto permite mantener separados los datos de prueba de la lógica de automatización.

Los valores definidos en data.py se utilizan para comprobar, entre otros datos:

Dirección de origen.

Dirección de destino.

Número telefónico.

Datos de tarjeta.

Código CVV.

Mensaje para el conductor.

La automatización utiliza estos datos para comprobar que la aplicación los procesa correctamente.

Reproducción de las pruebas

Para ejecutar las pruebas es necesario contar previamente con:

Python instalado.

PyCharm u otro IDE.

Google Chrome.

ChromeDriver compatible con la versión de Chrome.

Selenium instalado.

El proyecto Urban Routes.

El servidor de Urban Routes activo.

1. Abrir el proyecto

Abrir en PyCharm el proyecto:

qa-project-Urban-Routes-es

2. Configurar el servidor

Reiniciar el servidor de Urban Routes proporcionado por TripleTen.

Una vez iniciado, copiar la URL generada por el servidor.

Ejemplo:

urban_routes_url = "https://cnt-36623fa5-923e-4cea-8c0e-a506fa24471a.containerhub.tripleten-services.com?lng=es"

La URL debe actualizarse en main.py cada vez que sea necesario según el servidor proporcionado.

3. Verificar los datos

Revisar que los datos de prueba de data.py sean correctos.

4. Verificar ChromeDriver

Comprobar que chromedriver.exe se encuentre en la ubicación configurada en el proyecto.

5. Ejecutar las pruebas

Desde PyCharm se puede ejecutar el archivo de pruebas mediante pytest.

También puede ejecutarse desde la terminal:

pytest main.py

Si la configuración es correcta, Selenium abrirá Google Chrome y comenzará a ejecutar automáticamente el flujo definido en la prueba.

Flujo general de automatización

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

Estructura principal del proyecto

Una estructura aproximada del proyecto es:

qa-project-Urban-Routes-es/
│
├── chromedriver.exe
├── data.py
├── main.py
├── README.md
└── ...

main.py

Contiene la lógica principal de las pruebas automatizadas, los localizadores y las acciones realizadas mediante Selenium.

data.py

Contiene los datos utilizados durante las pruebas.

chromedriver.exe

Permite establecer la comunicación entre Selenium y Google Chrome.

README.md

Contiene la documentación del proyecto, las tecnologías utilizadas, las técnicas de automatización y las instrucciones para ejecutar las pruebas.

Resultado

El proyecto permitió automatizar el flujo principal de solicitud de un taxi en Urban Routes y practicar diferentes técnicas de automatización utilizando Selenium.

Durante el desarrollo también se resolvieron problemas relacionados con:

Compatibilidad entre Chrome y ChromeDriver.

Identificación de elementos mediante DevTools.

Selección de localizadores adecuados.

Interacción con elementos dinámicos.

Esperas explícitas.

Modales.

Confirmación mediante código SMS.

Formularios de pago.

Interacción con elementos de la interfaz.

Ejecución y depuración de pruebas con PyCharm y pytest.

Este proyecto permitió aplicar conocimientos de Python, Selenium, automatización web, DevTools, pruebas funcionales y gestión de código con Git/GitHub en un escenario práctico.