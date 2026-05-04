# Gestor de Biblioteca (Python + SQLite + Tkinter)

Aplicación de escritorio desarrollada en **Python** para la gestión básica de una biblioteca.

El proyecto sigue una arquitectura inspirada en **MVC (Modelo – Vista – Controlador)** y utiliza **SQLite** como base de datos, sin ORM, con el objetivo de trabajar primero los fundamentos de persistencia, consultas SQL y separación de responsabilidades antes de dar el salto a herramientas como **SQLAlchemy**.

---

## Objetivos del proyecto

Este proyecto nace como ejercicio práctico para consolidar conocimientos en:

* Programación orientada a objetos en Python
* Herencia, clases abstractas y factorías
* Persistencia de datos con SQLite
* Arquitectura por capas
* Desarrollo de interfaces gráficas con Tkinter
* Gestión de préstamos y devoluciones de artículos

---

## Funcionalidades implementadas

### Gestión de artículos

La biblioteca permite registrar distintos tipos de artículos:

* **Libros** — préstamo de 14 días
* **CDs** — préstamo de 3 días
* **DVDs** — préstamo de 3 días
* **Revistas** — préstamo de 7 días
* **Investigaciones** — no prestables

Cada artículo dispone de atributos comunes definidos en una clase abstracta `Article`:

* id
* type
* title
* creator
* genre
* location
* days_loan
* loanable

Los tipos concretos heredan de `Article` e incorporan su comportamiento específico.

---

### Gestión de usuarios

Los usuarios almacenan:

* nombre
* NIF
* fecha de nacimiento
* dirección
* email
* teléfono
* rol
* fecha de multa

---

### Gestión de préstamos

Implementado mediante:

* registro de préstamo
* devolución de préstamo
* cálculo de fecha límite de devolución
* control de artículos disponibles
* límite máximo de préstamos activos por usuario

---

### Consulta de catálogo

El usuario puede:

* seleccionar un tipo de artículo
* visualizar en una tabla (`ttk.Treeview`) los artículos disponibles
* prestar directamente desde la tabla

La tabla se refresca automáticamente después de registrar un préstamo.

---

## Arquitectura del proyecto

```text
Gestor_biblioteca/
│
├── Models/
│   ├── article.py
│   ├── books.py
│   ├── cds.py
│   ├── dvds.py
│   ├── investigation.py
│   ├── magazines.py
│   ├── users.py
│   
│
├── 
│
├── controller/
│   ├──factories/
│   │   ├── article_factory.py
│   │   └── user_factory.py
│   ├── article_service.py
│   ├── loan_service.py
│   └── user_service.py
│
├── views/
│   ├──assets/
│   ├── add_article_view.py
│   ├── add_loan_view.py
│   ├── add_user_view.py
│   ├── add_user_view.py
│   ├── admin_view.py
│   ├── loan_from_search_view.py
│   ├── return_article_view.py
│   └── user_view.py
│
├── DB/
│   ├── persistence.py
│   ├── script_sqlite.txt
│   └── library.db
│
├── main.py
├── README.md
└── utils.py
```

---

## Diseño técnico

### Modelos

Representan las entidades del dominio:

* `Article`
* `Book`
* `CD`
* `DVD`
* `Magazine`
* `Research`
* `User`

---

### Services (lógica de negocio)

Los servicios contienen la lógica de aplicación:

* validaciones
* comprobación de disponibilidad
* límite de préstamos
* cálculo de fechas
* coordinación con persistencia

Los servicios **no dependen de Tkinter**.

---

### Persistencia

La capa `persistence.py` encapsula:

* creación de base de datos
* creación de tablas
* consultas SQL
* inserciones
* actualizaciones

Toda la interacción con SQLite se centraliza aquí.

---

### Factories

Se utilizan para transformar filas de SQLite (`sqlite3.Row`) en objetos del dominio.

Ejemplo:

* `ArticleFactory`
* `UserFactory`

Esto permite trabajar con objetos Python en lugar de diccionarios o tuplas.

---

## Base de datos

SQLite se utiliza sin ORM.

### Tablas principales

### `article`

Almacena los datos comunes de los artículos.

### `users`

Almacena usuarios registrados.

### `loan`

Registra:

* usuario
* artículo
* fecha préstamo
* fecha límite
* fecha devolución
* multa

---

## Tecnologías utilizadas

* **Python 3**
* **SQLite3**
* **Tkinter**

---

## Instalación

### 1. Clonar repositorio

```bash
git clone https://github.com/jmrodriguez2552/gestor-biblioteca.git
cd gestor-biblioteca
```

---

### 2. Crear entorno virtual (opcional pero recomendado)

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. No requiere dependencias externas

Todo el proyecto utiliza librerías estándar de Python:

* sqlite3
* tkinter
* datetime
* enum
* abc

---

### 4. Crear base de datos

Ejecutar la inicialización de tablas desde el módulo de persistencia.

---

### 5. Ejecutar la aplicación

```bash
python main.py
```

---

## Ejemplo de flujo de uso

### Registrar artículo

El bibliotecario:

* abre la vista de alta
* selecciona tipo
* completa datos
* guarda

---

### Buscar artículos

El usuario:

* selecciona tipo
* pulsa buscar
* obtiene una tabla con artículos disponibles

---

### Registrar préstamo

Desde la tabla:

* selecciona artículo
* pulsa **Prestar artículo**
* introduce NIF
* se registra el préstamo
* la tabla se refresca automáticamente

---

## Aprendizajes principales

Durante el desarrollo se han trabajado especialmente:

* diseño orientado a objetos
* herencia y clases abstractas
* factorías
* enums
* separación de capas
* SQL relacional
* consultas de disponibilidad
* refresco de interfaz gráfica
* integración entre lógica de negocio y vistas

---

## Próximas mejoras

Posibles ampliaciones del proyecto:

* consulta de préstamos activos por usuario
* filtrado avanzado de catálogo
* búsqueda por título o autor
* migración futura a SQLAlchemy
* tests unitarios

---

## Autor
Jose Manuel Rodríguez

Proyecto desarrollado como práctica personal para consolidar fundamentos de desarrollo backend y aplicaciones de escritorio en Python.
