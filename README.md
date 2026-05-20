# Final ADA - Sistema de rutas en Colombia

Proyecto de consola en Python para consultar rutas entre ciudades de Colombia usando un grafo de carreteras. Permite buscar la mejor ruta por distancia, tiempo o costo, comparar criterios y visualizar el recorrido en un grafo.

## Requisitos

- Python 3.11 o superior
- Git

## Instalacion

1. Clona el repositorio:

```bash
git clone https://github.com/SamuArango01/Final-ADA.git
```

2. Entra a la carpeta del proyecto:

```bash
cd Final-ADA
```

3. Crea un entorno virtual:

```bash
python -m venv .venv
```

4. Activa el entorno virtual.

En Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

5. Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecucion

Con el entorno virtual activado, ejecuta:

```bash
python main.py
```

El programa mostrara un menu con las siguientes opciones:

- Ver ciudades disponibles
- Consultar mejor ruta
- Comparar rutas por distancia, tiempo y costo
- Ver red de carreteras en texto
- Visualizar el grafo
- Registrar una nueva carretera
- Salir

## Visualizacion del grafo

La visualizacion usa `networkx` y `matplotlib`. Cuando consultas una mejor ruta, el programa muestra el recorrido resaltado en el grafo:

- Las ciudades del recorrido aparecen en naranja.
- Las carreteras usadas aparecen en rojo.
- El resto del grafo queda en colores base.

## Estructura del proyecto

```text
.
|-- data.py
|-- graph.py
|-- main.py
|-- requirements.txt
`-- README.md
```

- `data.py`: carga las ciudades y carreteras iniciales.
- `graph.py`: contiene la clase `RoadGraph` y los algoritmos de busqueda.
- `main.py`: contiene el menu interactivo de consola.
- `requirements.txt`: lista las dependencias necesarias.

## Notas

Las carreteras registradas desde el menu solo se guardan durante la ejecucion actual del programa. Al cerrar el programa, se restauran los datos iniciales definidos en `data.py`.
