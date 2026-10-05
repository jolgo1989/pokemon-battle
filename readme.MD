# Pokémon Battle

Aplicación web educativa construida con **Flask** que consume la [PokéAPI](https://pokeapi.co/) para comparar dos Pokémon: muestra sus datos, su cadena evolutiva y permite enfrentarlos en una batalla simple basada en su poder de ataque.

Pensada como proyecto de aprendizaje de buenas prácticas backend con Flask: arquitectura modular, Blueprints, separación de responsabilidades y manejo de errores amigable.

## Screenshots

<p align="center">
  <img src="docs/main-page.png" alt="Página principal" width="70%">
</p>

<p align="center">
  <img src="docs/pokemon-results.png" alt="Resultado de la búsqueda" width="70%">
</p>

## Características

- Búsqueda de dos Pokémon por nombre.
- Visualización de nombre, imagen, tipo(s) y poder de ataque.
- Consulta de cadena evolutiva (`Pichu → Pikachu → Raichu`).
- Batalla entre los dos Pokémon, comparando su ataque, con mensaje de ganador o empate.
- Manejo de errores amigable: Pokémon inexistente, campos vacíos, fallos de conexión con la API.

## Stack técnico

- Python 3
- Flask + Blueprints
- Jinja2 (herencia de plantillas)
- `requests` para consumir la PokéAPI
- `python-dotenv` para variables de entorno
- HTML, CSS y JavaScript mínimo (mejora progresiva, no crítico)

## Estructura del proyecto

```
pokemon-battle/
│
├── app/
│   ├── __init__.py              # create_app()
│   ├── errors.py                # manejadores globales de error (404, 500)
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── pokemon_routes.py    # inicio, búsqueda, evoluciones
│   │   └── battle_routes.py     # batalla
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── exceptions.py        # excepciones propias
│   │   ├── pokeapi_service.py   # comunicación con PokéAPI
│   │   └── battle_service.py    # lógica de batalla (pura)
│   │
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── results.html
│   │   ├── pokemon.html
│   │   ├── evolutions.html
│   │   ├── battle.html
│   │   ├── error.html
│   │   └── _pokemon_card.html
│   │
│   └── static/
│       ├── css/style.css
│       └── js/main.js
│
├── tests/
│   ├── test_battle_service.py
│   └── test_pokeapi_service.py
│
├── config.py
├── run.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## Instalación

### 1. Clonar y crear el entorno virtual

```powershell
git clone <url-del-repositorio>
cd pokemon-battle
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Instalar dependencias

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configurar variables de entorno

Copia `.env.example` a `.env` y completa los valores:

```powershell
Copy-Item .env.example .env
```

Genera una `SECRET_KEY`:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Variables disponibles:

| Variable           | Descripción                                | Valor por defecto           |
| ------------------ | ------------------------------------------ | --------------------------- |
| `FLASK_DEBUG`      | Activa el modo depuración (`1`) o no (`0`) | `0`                         |
| `SECRET_KEY`       | Clave para firmar cookies y sesiones       | _(sin valor)_               |
| `POKEAPI_BASE_URL` | URL base de la PokéAPI                     | `https://pokeapi.co/api/v2` |
| `POKEAPI_TIMEOUT`  | Segundos máximos de espera por respuesta   | `5`                         |

### 4. Ejecutar la aplicación

```powershell
python run.py
```

Abre [http://127.0.0.1:5000](http://127.0.0.1:5000) en el navegador.

## Rutas

| Método | URL                           | Descripción                              |
| ------ | ----------------------------- | ---------------------------------------- |
| `GET`  | `/`                           | Formulario de búsqueda                   |
| `GET`  | `/search?pokemon1=&pokemon2=` | Busca y muestra ambos Pokémon            |
| `GET`  | `/pokemon/<name>/evolutions`  | Cadena evolutiva de un Pokémon           |
| `GET`  | `/battle?pokemon1=&pokemon2=` | Compara el ataque y determina el ganador |

## Pruebas

```powershell
pip install pytest
pytest
```

Las pruebas de `battle_service` no requieren conexión a internet (datos simulados). Las de `pokeapi_service` sí, porque consultan la API real.

### Casos de prueba manuales

| Caso                | Cómo probar                                                           |
| ------------------- | --------------------------------------------------------------------- |
| Búsqueda válida     | `pikachu` vs `charmander`                                             |
| Pokémon inexistente | `pikachuu`                                                            |
| Campo vacío         | Dejar un campo sin completar                                          |
| Empate en batalla   | `pikachu` vs `eevee` (ambos con ataque 55)                            |
| Error de conexión   | Cambiar temporalmente `POKEAPI_BASE_URL` a una URL inválida en `.env` |

## Flujo de datos

**Búsqueda:**

```
Usuario → Formulario → Blueprint → Service → PokéAPI → Service → Blueprint → Jinja2 → Usuario
```

**Batalla:**

```
Usuario → Battle Route → Battle Service → Comparación de ataque → Resultado → Jinja2 → Usuario
```

## Licencia

Proyecto educativo de uso libre.
