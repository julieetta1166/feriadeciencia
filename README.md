# feriadeciencia
ºProgramacion IV / Club de ciencias
ºIntegrantes: Mateo Ponce/Julieta Tessio
Resumen 
1. Python: Librerías Clave para Ciencia de Datos
Pandas
Uso principal: Manipulación y análisis de datos tabulares (estructurados en filas y columnas).

Atributos y métodos comunes:
.dtypes: Muestra el tipo de dato de cada columna.
.shape: Retorna una tupla con el número de filas y columnas.
.mean(), .min(), .max(): Calculan estadísticas básicas.
.count(): Cuenta los valores no nulos por columna.

Funciones importantes:
.head(n), .tail(n): Muestra las primeras o últimas n filas.
.describe(): Muestra estadísticas descriptivas resumidas.
.info(): Proporciona un resumen general del DataFrame.
.iloc[], .loc[]: Acceso a datos por índice o etiqueta.
.to_csv(), .to_excel(): Exportación de datos a archivos externos.

Ejemplo de ejercicio práctico:
Filtrar usuarios mayores de 30 años provenientes de Canadá, Alemania o Francia.

Matplotlib

Uso principal: Creación de visualizaciones básicas.

Componentes clave:
pyplot: Módulo principal para generar gráficos.
figure, subplots(): Configuración de gráficos y figuras.

Tipos de gráficos comunes:
-.Línea: plt.plot()
-Barras: plt.bar()
-Dispersión: plt.scatter()
-Histograma: plt.hist()
-Elementos de personalización:
-Título y etiquetas: plt.title(), plt.xlabel(), plt.ylabel()
-Leyenda: plt.legend()
-Cuadrícula: plt.grid(True)
-Guardar imagen: plt.savefig('nombre.png')

Seaborn

-Uso principal: Visualización estadística avanzada y estilizada (basado en Matplotlib).
-Gráficos más utilizados:
-Dispersión: sns.scatterplot()
-Histograma: sns.histplot()
-Caja (boxplot): sns.boxplot()
-Barras: sns.barplot()
-Violín: sns.violinplot()

Personalización combinada con Matplotlib:
Título y ejes: plt.title(), plt.xlabel(), plt.ylabel()

2. Inteligencia Artificial (IA)

Definición: Área de la informática que desarrolla sistemas capaces de simular comportamientos inteligentes.

Tipos de IA:
-IA Débil: Diseñada para tareas específicas (por ejemplo: asistentes virtuales como Siri o Alexa).
-IA General (AGI): Capacidad de realizar cualquier tarea cognitiva humana (actualmente teórica).
-Superinteligencia (ASI): Inteligencia superior a la humana (hipotética y futura).

Aplicaciones comunes:
-Diagnóstico médico asistido
-Vehículos autónomos
-Traducción automática de idiomas

3. Machine Learning (Aprendizaje Automático)

Definición: Rama de la IA que se enfoca en desarrollar algoritmos capaces de aprender a partir de datos.

Tipos de aprendizaje:
-Supervisado: Utiliza datos con etiquetas (ejemplo: clasificación de correos spam).
-No supervisado: Analiza patrones en datos no etiquetados (ejemplo: segmentación de clientes).
-Por refuerzo: Aprende a través de la interacción y retroalimentación (ejemplo: juegos como AlphaGo).
-Aprendizaje profundo (Deep Learning): Utiliza redes neuronales profundas para tareas complejas como reconocimiento facial o voz.

Aplicaciones típicas:
-Sistemas de recomendación personalizados
-Predicción de enfermedades

Mantenimiento predictivo en la industria

4. DataFrame vs Dataset
DataFrame
-Estructura tabular con filas y columnas.
-Usado principalmente en Pandas (Python) o R.
-Admite tipos de datos heterogéneos por columna.
-Ideal para análisis estadístico y exploración de datos.

Dataset
-Conjunto de datos que puede incluir texto, imágenes, audio, tablas, etc.
-No siempre tiene una estructura fija.
-Usado como fuente de entrenamiento o prueba para modelos de ML e IA.

5. Big Data: Las 5 V

-Volumen: Manejo de grandes cantidades de datos (terabytes, petabytes).
-Velocidad: Procesamiento en tiempo real o casi en tiempo real (ej. redes sociales, bolsa de valores).
-Variedad: Datos estructurados (tablas), no estructurados (imágenes, audio) y semiestructurados (JSON, XML).
-Veracidad: Fiabilidad, calidad y precisión de los datos.
-Valor: Utilidad de los datos para generar conocimiento o decisiones efectivas.

Aplicaciones clave:
-Salud: Diagnóstico predictivo y prevención.
-Comercio minorista: Recomendaciones en tiempo real y análisis de comportamiento de clientes.
-Transporte: Optimización de rutas y funcionamiento de vehículos autónomos.

Herramientas comunes:
-Almacenamiento: Hadoop, Amazon S3
-Procesamiento: Apache Spark, Apache Flink
-Limpieza y preparación de datos: Pandas, OpenRefine

# Resumen de Ciencia de Datos con Python

## 1. Python: Librerías Clave para Ciencia de Datos

### Pandas

**Uso principal:** Manipulación y análisis de datos tabulares (estructurados en filas y columnas).

**Atributos y métodos comunes:**

- `.dtypes`: Muestra el tipo de dato de cada columna.
- `.shape`: Retorna una tupla con el número de filas y columnas.
- `.mean()`, `.min()`, `.max()`: Calculan estadísticas básicas.
- `.count()`: Cuenta los valores no nulos por columna.

**Funciones importantes:**

- `.head(n)`, `.tail(n)`: Muestra las primeras o últimas *n* filas.
- `.describe()`: Muestra estadísticas descriptivas resumidas.
- `.info()`: Proporciona un resumen general del DataFrame.
- `.iloc[]`, `.loc[]`: Acceso a datos por índice o etiqueta.
- `.to_csv()`, `.to_excel()`: Exportación de datos a archivos externos.

**Ejemplo de ejercicio práctico:**

- Filtrar usuarios mayores de 30 años provenientes de Canadá, Alemania o Francia.

---

### Matplotlib

**Uso principal:** Creación de visualizaciones básicas.

**Componentes clave:**

- `pyplot`: Módulo principal para generar gráficos.
- `figure`, `subplots()`: Configuración de gráficos y figuras.

**Tipos de gráficos comunes:**

- Línea: `plt.plot()`
- Barras: `plt.bar()`
- Dispersión: `plt.scatter()`
- Histograma: `plt.hist()`

**Elementos de personalización:**

- Título y etiquetas: `plt.title()`, `plt.xlabel()`, `plt.ylabel()`
- Leyenda: `plt.legend()`
- Cuadrícula: `plt.grid(True)`
- Guardar imagen: `plt.savefig('nombre.png')`

---

### Seaborn

**Uso principal:** Visualización estadística avanzada y estilizada (basado en Matplotlib).

**Gráficos más utilizados:**

- Dispersión: `sns.scatterplot()`
- Histograma: `sns.histplot()`
- Caja (boxplot): `sns.boxplot()`
- Barras: `sns.barplot()`
- Violín: `sns.violinplot()`

**Personalización combinada con Matplotlib:**

- Título y ejes: `plt.title()`, `plt.xlabel()`, `plt.ylabel()`

---

## 2. Inteligencia Artificial (IA)

**Definición:** Área de la informática que desarrolla sistemas capaces de simular comportamientos inteligentes.

**Tipos de IA:**

- **IA Débil:** Diseñada para tareas específicas (por ejemplo: asistentes virtuales como Siri o Alexa).
- **IA General (AGI):** Capacidad de realizar cualquier tarea cognitiva humana (actualmente teórica).
- **Superinteligencia (ASI):** Inteligencia superior a la humana (hipotética y futura).

**Aplicaciones comunes:**

- Diagnóstico médico asistido
- Vehículos autónomos
- Traducción automática de idiomas

---

## 3. Machine Learning (Aprendizaje Automático)

**Definición:** Rama de la IA que se enfoca en desarrollar algoritmos capaces de aprender a partir de datos.

**Tipos de aprendizaje:**

- **Supervisado:** Utiliza datos con etiquetas (ejemplo: clasificación de correos spam).
- **No supervisado:** Analiza patrones en datos no etiquetados (ejemplo: segmentación de clientes).
- **Por refuerzo:** Aprende a través de la interacción y retroalimentación (ejemplo: juegos como AlphaGo).
- **Aprendizaje profundo (Deep Learning):** Utiliza redes neuronales profundas para tareas complejas como reconocimiento facial o voz.

**Aplicaciones típicas:**

- Sistemas de recomendación personalizados
- Predicción de enfermedades
- Mantenimiento predictivo en la industria

---

## 4. DataFrame vs Dataset

### DataFrame

- Estructura tabular con filas y columnas.
- Usado principalmente en Pandas (Python) o R.
- Admite tipos de datos heterogéneos por columna.
- Ideal para análisis estadístico y exploración de datos.

### Dataset

- Conjunto de datos que puede incluir texto, imágenes, audio, tablas, etc.
- No siempre tiene una estructura fija.
- Usado como fuente de entrenamiento o prueba para modelos de ML e IA.

---

## 5. Big Data: Las 5 V

1. **Volumen:** Manejo de grandes cantidades de datos (terabytes, petabytes).
2. **Velocidad:** Procesamiento en tiempo real o casi en tiempo real (ej. redes sociales, bolsa de valores).
3. **Variedad:** Datos estructurados (tablas), no estructurados (imágenes, audio) y semiestructurados (JSON, XML).
4. **Veracidad:** Fiabilidad, calidad y precisión de los datos.
5. **Valor:** Utilidad de los datos para generar conocimiento o decisiones efectivas.

**Aplicaciones clave:**

- Salud: Diagnóstico predictivo y prevención.
- Comercio minorista: Recomendaciones en tiempo real y análisis de comportamiento de clientes.
- Transporte: Optimización de rutas y funcionamiento de vehículos autónomos.

**Herramientas comunes:**

- **Almacenamiento:** Hadoop, Amazon S3
- **Procesamiento:** Apache Spark, Apache Flink
- **Limpieza y preparación de datos:** Pandas, OpenRefine

---

## 6. Tareas pendientes

Lista de tareas sugeridas para continuar aprendiendo y practicando:

- [x] Repasar fundamentos de Pandas y practicar filtrado de datos.
- [x] Crear gráficos básicos con Matplotlib y Seaborn.
- [ ] Implementar un modelo de machine learning supervisado.
- [ ] Estudiar algoritmos de aprendizaje no supervisado.
- [ ] Leer documentación oficial de cada librería mencionada.
- [ ] Realizar un proyecto integrador usando Pandas, ML y visualización.
