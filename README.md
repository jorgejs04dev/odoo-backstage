# BackStage Rent · Módulo de alquileres para Odoo

**Alumno/a:** *Jorge Jaime Sena* · SGE · 2.º DAM · IES El Majuelo

## Apartado 0 · Mi instalación de Odoo

> Sustituye todo lo que está en *cursiva* y borra las líneas que empiezan por `>`. Escribe con tus palabras.

### 1. Mi equipo, el sistema operativo y la base de datos

| | |
|---|---|
| Sistema operativo de mi equipo | *Ubuntu del aula* |
| Sistema operativo dentro del contenedor de Odoo | *Ubuntu 24.04.5 LTS* |
| Gestor de base de datos y versión | *psql (PostgreSQL) 16.16 (Debian 16.16-1.pgdg13+1)* |
| Versión de Odoo y puerto | *odoo:19.0 8070* |

*Utilizamos Docker para que el programa vaya ligado con las dependencias y así no tener problemas al utilizar diferentes dispositivos*

### 2. Arquitectura

> Completa el esquema con los datos de tu `docker-compose.yml`.

```text
Navegador ──puerto 8069──▶ contenedor odoo ──▶ contenedor db
                                   │                  │
                    volumen Odoo_web_data y addons  volumen odoo_db_data
```

*El cliente muestra la interfaz y se comunica con el servidor por el puerto 8079.
 El servidor de Odoo se comunica con los datos, accede a los addons y al volumen de web_data. 
 La capa de datos se conecta con el servidor por el puerto 5432 y se comunica con la base de datos.*

### 3. Comprobación y copia de seguridad

![docker compose ps](docs/ps.png)

*Docker compose ps enseña los contenedores que se están ejecutando, en este caso aparecen el de Odoo y el de la base de datos, como debería ser.*

*Copia de seguridad: backstage_2026-11-25_14-48-35.zip y tamaño del zip: 2.0Mb.  Lo guardo en /home/alumno/Escritorio/Jorge Jaime Sena/SGE/backup db backstage*

### 4. Licencia

*Odoo Comunity es gratuita y de código abierto. Odoo enterprise es de pago, pero viene con más funcionalidades. Por ejemplo, Enterprise viene con varias funcionalidades de contabilidad integradas.
La licencia que tenemos en el manifest es LGPL-3, por lo que podemos utilizar, modificar el código y hasta distribuirlo si quisiéramos.*

### 5. Incidencias

| Issue | Problema | Causa | Solución |
|---|---|---|---|
| *[#1](enlace a la issue)* | | | |


## Apartado 1 · Mi módulo `backstage_rent`


### 1. Modelos y campos

#### `backstage.equipo`

| Campo | Tipo | Para qué sirve |
|---|---|---|
| `name` | `Char` | Es el nombre del equipo |
| `categoria` | `Selection` | Deja elegir entre diferentes categorías |
| `precio_dia` | `Float` | Indica lo que cuesta el alquiler de cada equipo por dia. |
| `estado` | `Selection` | Indica el estado actual (disponible, alquilado, reparación) del equipo.  |
| `imagen` | `Image` | Representa la imagen del equipo |
| `alquiler_ids` | `One2many` | Indica los alquileres cuyo equipo_id es este equipo |
| `fecha_compra` | `Date` | Representa la fecha de compra del equipo |
| `notas` | `Text` | Permite añadir una nota al equipo |
| `active` | `Boolean` | Permite saber si el producto está disponible o descatalogado |

#### `backstage.alquiler`

| Campo | Tipo | Para qué sirve |
|---|---|---|
| `equipo_id` | `Many2one` | Un equipo puede tener muchos alquileres |
| `cliente_id` | `Many2one` | Un cliente puede tener muchos alquileres |
| `fecha_inicio` y `fecha_fin` | `Date` | Indican las fechas de inicio y fin respectivamente |
| `estado` | `Selection` | Indica el estado del alquiler  |
| `dias` y `total` | `Integer y Float`  | Días calcula cuántos días está retrasado un alquiler. Total calcula el monto de un alquiler incluyendo los días de retraso|

### 2. Cómo se calcula el total

`_compute_total` es un método que calcula el total de un alquiler. Para ello, primero calcula los días de retraso y luego multiplica el precio por día del equipo por la cantidad de días que ha estado alquilado.
 `@api.depends`  es un decorador que indica que el método depende de los campos `fecha_inicio`, `fecha_fin` y `equipo_id.precio_dia`. Si alguno de estos campos cambia, el método se ejecutará automáticamente para recalcular el total.

```python
def _compute_total(self):
        for alquiler in self:
            if alquiler.fecha_inicio and alquiler.fecha_fin:
                alquiler.dias = (alquiler.fecha_fin - alquiler.fecha_inicio).days + 1
            else:
                alquiler.dias = 0
            alquiler.total = alquiler.dias * alquiler.equipo_id.precio_dia

```

### 3. Consultas con `odoo shell`

```python
equipos.search([('precio_dia', '>', 50)]).mapped('name')
#['Sony FX3', 'Canon R6', 'DJI Mavic 3']

equipos.search_count([('estado', '=', 'reparacion')])
# 1

alquileres.search([('estado', '=', 'en_curso')]).mapped('total')
# [280.0, 210.0, 175.0]
```

### 4. Capturas

![Catálogo de equipos](docs/catalogo.png)

![Formulario de un alquiler con su total](docs/alquiler.png)