# Proyecto Final – Framework de Automatización de Pruebas

## Propósito

Framework de pruebas automatizadas en Python que combina:

- **Pruebas de UI** con Selenium WebDriver sobre [saucedemo.com](https://www.saucedemo.com), usando el patrón **Page Object Model**.
- **Pruebas de API** con `requests` sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com).
- **Datos de prueba externos** (JSON y CSV) con parametrización de pytest.
- **Reportes HTML** con capturas de pantalla automáticas de los tests fallidos, y **logging** detallado de cada paso.
- **CI/CD** con GitHub Actions: las pruebas se ejecutan en cada push y los reportes quedan como artefactos.

## Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3.10+ | Lenguaje principal |
| Pytest | Framework de testing, fixtures y parametrización |
| Selenium WebDriver | Automatización del navegador (Chrome) |
| Requests | Pruebas de API REST |
| pytest-html | Reporte HTML con capturas embebidas |
| logging (stdlib) | Registro de pasos en `reports/ejecucion.log` |
| Git + GitHub + GitHub Actions | Control de versiones e integración continua |

## Estructura del proyecto

```
.
├── .github/workflows/tests.yml   # Pipeline de CI (pytest headless + artefactos)
├── conftest.py                   # Fixtures (driver, login, api) y hook de capturas
├── pytest.ini                    # Markers, reporte HTML y configuración de logging
├── requirements.txt
├── run_tests.sh                  # Script para ejecutar las pruebas y abrir el reporte
├── datos/                        # Datos de prueba externos
│   ├── usuarios.json             #   credenciales válidas e inválidas
│   ├── checkout.csv              #   compradores y productos para el checkout
│   └── api_posts.json            #   payloads e ids para la API
├── pages/                        # Page Object Model
│   ├── base_page.py              #   acciones genéricas con esperas explícitas + logging
│   ├── header_component.py       #   menú, logout y carrito (compartido)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── product_page.py
│   ├── cart_page.py
│   └── checkout_page.py          #   datos del comprador, resumen y confirmación
├── utils/
│   ├── config.py                 # URLs, timeouts, rutas, modo headless
│   ├── data_loader.py            # lectura de JSON / CSV
│   └── api_client.py             # cliente HTTP con logging de cada request
├── tests/
│   ├── ui/                       # login, inventario, carrito, checkout, sesión
│   └── api/                      # GET, POST, PUT, DELETE, errores y flujos encadenados
└── reports/                      # (generado) reporte.html, ejecucion.log, screenshots/
```

Los tests solo describen **qué** se valida; el **cómo** se interactúa con cada página vive en `pages/`. Si cambia un selector, se corrige en un único lugar.

## Casos de prueba

### UI – saucedemo.com (`tests/ui`)

| Archivo | Qué cubre | Datos |
|---|---|---|
| `test_login.py` | Login exitoso; login inválido (contraseña incorrecta, usuario inexistente, bloqueado, campos vacíos) ❌ | `usuarios.json` |
| `test_inventario.py` | Listado y controles; ordenar por precio y nombre (4 órdenes); detalle de producto | parametrizado |
| `test_carrito.py` | Agregar producto, agregar dos y quitar uno, contador del carrito | – |
| `test_checkout.py` | **Flujo completo**: login → carrito → checkout → resumen (valida subtotal) → confirmación; checkout con datos faltantes ❌ | `checkout.csv` |
| `test_sesion.py` | Logout; acceso al inventario sin login ❌ | – |

❌ = escenario negativo (marker `negativo`).

### API – JSONPlaceholder (`tests/api/test_posts.py`)

- **GET**: listado de posts (estructura y tipos de cada campo), post por id, filtro por `userId`, id inexistente → **404**.
- **POST**: creación de posts → **201** y validación del contenido devuelto.
- **PUT** y **DELETE**: actualización y eliminación → **200**.
- **Encadenamiento**: usuario → sus posts → comentarios del primer post; crear un post y eliminarlo usando el id devuelto.

> JSONPlaceholder es una API simulada: responde como si creara/borrara, pero no persiste los cambios.

## Instalación

Requisitos: Python 3.10 o superior y Google Chrome (Selenium Manager descarga el driver automáticamente).

```bash
git clone <url-del-repositorio>
cd <carpeta-del-repositorio>
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecución

```bash
pytest                              # todas las pruebas (UI + API)
pytest -m api                       # solo API
pytest -m ui                        # solo UI
pytest -m negativo                  # solo escenarios negativos
pytest tests/ui/test_checkout.py    # un archivo
pytest -k "login and not invalido"  # filtrar por nombre
HEADLESS=1 pytest                   # sin abrir ventana de Chrome
```

En Windows (PowerShell), el modo headless se activa con `$env:HEADLESS="1"; pytest`.

### Script de ejecución

`run_tests.sh` crea el entorno virtual si no existe, limpia los reportes anteriores, ejecuta las pruebas y abre el reporte HTML al terminar:

```bash
./run_tests.sh                  # todas las pruebas (UI + API)
./run_tests.sh ui               # solo UI
./run_tests.sh api              # solo API
./run_tests.sh negativo         # solo escenarios negativos
./run_tests.sh todo --headless  # sin abrir ventana de Chrome
./run_tests.sh ui -k login      # argumentos extra se pasan a pytest
```

Cada test de UI abre su propio navegador, así que las pruebas son independientes: si una falla, las demás se ejecutan igual.

## Cómo interpretar los reportes

Después de cada ejecución se genera la carpeta `reports/`:

- **`reports/reporte.html`** – abrir en el navegador.
  - El resumen superior muestra cuántos tests **pasaron**, **fallaron**, se saltearon o dieron error, y la duración total.
  - La tabla lista cada test con su **resultado** y su **duración**; se puede filtrar por estado y ordenar por columna.
  - Al expandir un test fallido se ve el error de la assertion, el log capturado, la **captura de pantalla** del navegador en el momento del fallo y la URL donde estaba.
- **`reports/ejecucion.log`** – log detallado con fecha y hora: inicio y fin de cada test, cada acción sobre la página (abrir URL, clicks, textos ingresados) y cada request a la API con su código de estado y tiempo de respuesta. Es lo primero que conviene leer para depurar.
- **`reports/screenshots/`** – capturas de los tests fallidos, con nombre `fallo_<nombre_del_test>_<AAAAMMDD_HHMMSS>.png`.

### En GitHub Actions

Cada push ejecuta el workflow **Pruebas automatizadas**. En la pestaña *Actions* → la ejecución → sección *Artifacts* se descarga `reportes-pruebas`, que contiene el reporte HTML, el log y las capturas.

## Cómo agregar nuevas pruebas

1. Si la prueba usa una página nueva, crear su clase en `pages/` heredando de `BasePage` (o de `HeaderComponent` si tiene el encabezado) con sus locators y acciones.
2. Si necesita datos, agregarlos en `datos/` y leerlos con `cargar_json` / `cargar_csv`.
3. Crear `tests/ui/test_<algo>.py` o `tests/api/test_<algo>.py` usando las fixtures `driver`, `login_page`, `inventario` o `api`.
