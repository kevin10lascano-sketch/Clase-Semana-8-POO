# Sistema de Biblioteca con aplicación de principios SOLID

## Descripción del proyecto

Este proyecto consiste en el desarrollo de un sistema básico de biblioteca implementado en **Python** bajo una **arquitectura modular**, utilizando los conceptos fundamentales de la **Programación Orientada a Objetos (POO)**.

Su principal propósito es demostrar, mediante un ejemplo práctico y sencillo, cómo los **principios SOLID** permiten mejorar la organización del código sin incrementar innecesariamente la complejidad del proyecto.

El sistema se ejecuta mediante consola y permite registrar materiales bibliográficos, registrar usuarios y visualizar la información almacenada.

---

# Objetivo del proyecto

Desarrollar una aplicación orientada a objetos que permita comprender cómo una correcta organización de clases facilita la construcción de programas más claros, reutilizables y fáciles de mantener.

Durante el desarrollo se aplican los principios fundamentales de diseño orientado a objetos, manteniendo una estructura sencilla para favorecer el aprendizaje.

---

# Estructura del proyecto

```text
biblioteca_app/
├── modelos/
│   ├── __init__.py
│   ├── material.py
│   ├── libro.py
│   ├── revista.py
│   └── usuario.py
├── servicios/
│   ├── __init__.py
│   └── biblioteca.py
├── main.py
└── README.md
```

La organización del proyecto sigue una arquitectura modular donde cada carpeta posee una responsabilidad claramente definida.

---

# Organización del proyecto

## Carpeta modelos

La carpeta **modelos** contiene las clases que representan las entidades principales del sistema.

Cada clase modela un objeto del mundo real y almacena únicamente la información que le corresponde.

Está conformada por:

- MaterialBibliografico
- Libro
- Revista
- Usuario

Estas clases representan los datos y el comportamiento propio de cada entidad.

---

## Carpeta servicios

La carpeta **servicios** contiene la lógica principal de la aplicación.

En este proyecto existe la clase:

- Biblioteca

Su responsabilidad consiste en administrar la información registrada por el sistema.

Entre sus funciones principales se encuentran:

- registrar materiales
- registrar usuarios
- listar materiales
- listar usuarios
- validar registros duplicados

Esta clase no solicita información al usuario ni controla el menú principal.

---

## Archivo main.py

El archivo **main.py** representa el punto de entrada del programa.

Su responsabilidad consiste en:

- mostrar el menú principal;
- solicitar información mediante teclado;
- crear los objetos necesarios;
- llamar a los métodos del servicio Biblioteca;
- presentar los resultados obtenidos.

De esta forma se mantiene separada la interacción con el usuario de la lógica del negocio.

---

# Funcionalidades implementadas

El sistema permite realizar las siguientes operaciones:

- Registrar libros.
- Registrar revistas.
- Registrar usuarios.
- Visualizar los materiales registrados.
- Visualizar los usuarios registrados.

Toda la información permanece almacenada en memoria durante la ejecución del programa.

---

# Aplicación de los principios SOLID

Este proyecto incorpora los principios SOLID de forma progresiva para comprender cómo mejoran la organización del software.

No se busca memorizar cada principio, sino observar cómo pueden aplicarse en un proyecto real.

---

# S — Principio de Responsabilidad Única (SRP)

## Definición

El principio de responsabilidad única establece que una clase debe tener una única responsabilidad o una única razón para cambiar.

En otras palabras, cada clase debe encargarse de una tarea específica dentro del sistema.

---

## Aplicación en el proyecto

Cada componente posee una función claramente definida.

### MaterialBibliografico

Representa las características comunes de todos los materiales.

### Libro

Representa únicamente un libro.

### Revista

Representa únicamente una revista.

### Usuario

Representa únicamente un usuario registrado.

### Biblioteca

Administra las colecciones del sistema.

### main.py

Controla la interacción con el usuario mediante el menú.

---

## Beneficio obtenido

Al separar correctamente las responsabilidades:

- el código resulta más fácil de comprender;
- las clases son más pequeñas;
- el mantenimiento es más sencillo;
- las modificaciones afectan únicamente a la clase correspondiente.

---

# O — Principio Abierto/Cerrado (OCP)

## Definición

Este principio indica que un sistema debe estar:

- abierto para extender nuevas funcionalidades;
- cerrado para modificar el código que ya funciona correctamente.

---

## Aplicación en el proyecto

Inicialmente el sistema puede trabajar únicamente con libros.

Posteriormente se incorpora la clase:

- Revista

sin modificar la lógica principal del servicio Biblioteca.

La clase Biblioteca continúa registrando materiales utilizando el mismo método.

```python
registrar_material(material)
```

No fue necesario crear un método diferente para cada nuevo tipo de material.

---

## Beneficio obtenido

Cuando en el futuro sea necesario agregar nuevas clases como:

- Periódico
- Tesis
- Audiolibro

únicamente será necesario crear una nueva clase heredando de MaterialBibliografico.

El resto del sistema continuará funcionando correctamente.

---

# L — Principio de Sustitución de Liskov (LSP)

## Definición

Una clase hija debe poder utilizarse en lugar de su clase padre sin alterar el comportamiento esperado del programa.

---

## Aplicación en el proyecto

La clase Biblioteca administra una colección de objetos de tipo:

```python
MaterialBibliografico
```

Dentro de esa colección pueden almacenarse indistintamente:

- Libro
- Revista

Ambos objetos pueden utilizarse porque respetan el comportamiento definido por la clase base.

El método:

```python
mostrar_informacion()
```

es implementado por cada clase hija.

Esto permite que Biblioteca simplemente invoque:

```python
material.mostrar_informacion()
```

sin preocuparse por el tipo específico del objeto.

---

## Beneficio obtenido

El servicio trabaja con una única referencia común.

No necesita preguntar constantemente si el objeto corresponde a un libro o una revista.

Esto facilita el mantenimiento y reduce la cantidad de condiciones dentro del código.

---

# I — Principio de Segregación de Interfaces (ISP)

## Definición

Este principio establece que una clase no debería verse obligada a implementar comportamientos que realmente no necesita.

---

## Aplicación en el proyecto

Debido a que el sistema posee un nivel introductorio, este principio únicamente se presenta de forma conceptual.

No se implementan interfaces adicionales porque aumentarían innecesariamente la complejidad del ejercicio.

En una versión futura podrían existir capacidades como:

- prestar materiales;
- descargar materiales digitales;
- reservar materiales.

En ese escenario cada clase implementaría únicamente las operaciones que realmente le corresponden.

---

## Beneficio obtenido

El proyecto mantiene una complejidad adecuada para una práctica inicial, dejando este principio como una mejora para proyectos de mayor tamaño.

---

# D — Principio de Inversión de Dependencias (DIP)

## Definición

Este principio propone que las clases principales dependan de abstracciones y no directamente de implementaciones concretas.

---

## Aplicación en el proyecto

Para mantener el ejercicio sencillo, este principio se estudia únicamente desde el punto de vista conceptual.

La clase Biblioteca almacena la información mediante listas internas.

En aplicaciones profesionales podría reemplazarse fácilmente este almacenamiento por:

- archivos;
- bases de datos;
- servicios web.

La estructura modular desarrollada facilita esa futura evolución.

---

## Beneficio obtenido

El estudiante comprende que un proyecto puede crecer sin necesidad de modificar completamente su arquitectura.

---

# Aplicación del polimorfismo

El polimorfismo se observa cuando distintas clases implementan un mismo método produciendo resultados diferentes.

En este proyecto:

- Libro implementa mostrar_informacion().
- Revista implementa mostrar_informacion().

Aunque ambos métodos poseen el mismo nombre, cada uno devuelve información específica del objeto correspondiente.

La clase Biblioteca simplemente ejecuta:

```python
material.mostrar_informacion()
```

Python determina automáticamente cuál implementación debe utilizar según el tipo del objeto.

---

# Relación entre herencia y SOLID

La herencia únicamente se utiliza cuando existe una relación lógica entre las clases.

En este proyecto:

```
MaterialBibliografico
│
├── Libro
└── Revista
```

Libro y Revista representan tipos de materiales bibliográficos.

Sin embargo:

```
Usuario
```

no hereda de MaterialBibliografico porque un usuario no es un material de biblioteca.

Este ejemplo permite comprender que la herencia no debe utilizarse únicamente porque dos clases pertenezcan al mismo proyecto.

---

# Flujo general del programa

El funcionamiento del sistema sigue el siguiente proceso:

```text
Usuario
    │
    ▼
Selecciona una opción del menú
    │
    ▼
main.py solicita la información
    │
    ▼
Se crea el objeto correspondiente
    │
    ▼
Biblioteca procesa la operación
    │
    ▼
Se actualizan las colecciones
    │
    ▼
Se presenta el resultado al usuario
```

Este flujo mantiene claramente separadas las responsabilidades entre los diferentes componentes del sistema.

---

# Buenas prácticas implementadas

Durante el desarrollo del proyecto se aplicaron diversas buenas prácticas de programación, entre ellas:

- Arquitectura modular.
- Separación de responsabilidades.
- Uso de herencia cuando existe una relación válida.
- Aplicación de polimorfismo.
- Encapsulamiento mediante atributos protegidos.
- Uso de propiedades (`@property`) para acceder a la información.
- Métodos documentados mediante cadenas de documentación (*docstrings*).
- Anotaciones de tipos de datos (*Type Hints*).
- Nombres descriptivos para clases, métodos y atributos.
- Organización del código siguiendo el principio de responsabilidad única.

Estas prácticas permiten obtener un código más legible, mantenible y preparado para futuras mejoras.

---

# Tecnologías utilizadas

- Python 3
- Programación Orientada a Objetos
- Visual Studio Code
- Git
- GitHub

---

# Ejecución del proyecto

Ubicarse dentro de la carpeta principal del proyecto y ejecutar:

```bash
python main.py
```

o, dependiendo del sistema operativo:

```bash
python3 main.py
```

---

# Conclusiones

- La organización de un proyecto no depende únicamente de crear carpetas, sino de distribuir correctamente las responsabilidades entre las clases.

- Los principios SOLID ayudan a desarrollar aplicaciones más claras, reutilizables y fáciles de mantener.

- La arquitectura modular utilizada en este proyecto facilita la separación entre modelos, servicios y el punto de entrada del programa.

- La combinación de herencia, polimorfismo y responsabilidades bien definidas permite construir aplicaciones preparadas para crecer sin incrementar innecesariamente su complejidad.