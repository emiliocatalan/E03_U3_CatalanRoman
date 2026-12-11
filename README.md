# H03 | Viga bicapa automatizada en APDL y PyMAPDL
Modelo obligatorio 2D de ancho común 200 mm. No sustituya esta geometría por una sección de anchos distintos.
Se suministran datos, conectividad conforme, distribución consistente de la carga y gestión de casos.
Se evalúan los bloques mecánicos que usted complete, su verificación e interpretación.

1. Lea la consigna de Moodle y `CONTRATO_RESULTADOS.md`. Ejecute `python -m pytest -q`.
2. Complete `apdl/modelo_base.mac` y ejecute `python src/ejecutar_apdl_base.py` (M1).
3. Complete `src/modelo.py`: propiedades, contorno/carga y extracción. Complete `src/referencia.py` por separado.
4. Ejecute `python src/estudio.py --fase convergencia`. Compare M1 con el caso APDL.
5. Justifique la malla elegida y ejecute, por ejemplo, `python src/estudio.py --fase parametrico --malla M2` (no elija M2 sin evidencia).
6. Agregue `src/postproceso.py` para regenerar verificacion.csv, tabla de convergencia y figuras desde los CSV, sin valores pegados manualmente.
7. Congele producto e informe antes del cuestionario. Cada integrante entregará su defensa individual usando `defensa/main.tex`.

Los `NotImplementedError` son deliberados. El lanzador marca los casos fallidos y no los transforma en ceros válidos.
La equivalencia APDL/PyMAPDL debe explicarse con al menos tres bloques: materiales/elementos, cargas/restricciones, resultados.
La automatización evaluada utiliza métodos PyMAPDL y funciones; no basta envolver un script opaco con `mapdl.input`.
## Entorno y ejecución
Abra la carpeta de la actividad (no una carpeta superior) en VS Code. Use el intérprete del entorno del laboratorio.
Para un entorno propio: `python -m venv .venv`, active ese entorno y ejecute `python -m pip install -r requirements.txt`.
En Windows puede ejecutar `.venv\Scripts\python.exe` sin cambiar la política de PowerShell. En Linux use `.venv/bin/python`.
Las actividades T06, T07 y H03 necesitan un motor MAPDL instalado y una licencia accesible. El paquete Python no los incluye.
El lanzador suministrado inicia y cierra solo su propia sesión local. Para un servidor del laboratorio utilice el acceso provisto por el docente.
No comparta credenciales ni exponga puertos del solver. No ejecute código recibido sin revisarlo.
Los bloques PENDIENTE/NotImplementedError son trabajo del estudiante, no fallos del entorno.

## Informe y entrega
Reutilice `informe/main.tex`: es la plantilla U1 con el contenido orientador actualizado.
Conserve `README.md`, entradas, código, CSV, logs y versiones. Incluya el PDF compilado y todas sus fuentes.
Complete `entrega.json` y `USO_IA.md`; copie la URL real del repositorio y el hash completo del commit evaluado.
No incluya `.venv`, `.git`, credenciales ni archivos binarios grandes del solver. Los logs textuales sí se entregan.
Las tolerancias comprueban resultados; no confunda un test que pasa con validación experimental.

## Preentrega
Ejecute `python verificar_entrega.py .` para detectar archivos faltantes; no ejecuta el código ni reemplaza la rúbrica. Las advertencias son de estructura, no una nota.
Tras verificar su entorno, registre sus versiones con `python -m pip freeze > requirements-lock.txt`. No incluya `.venv` en la entrega.

## Estado de este avance (10-12-2026)
Se completaron los bloques de `apdl/modelo_base.mac`, `src/modelo.py` y `src/referencia.py`, y se agregó `src/postproceso.py`. Se conservaron la geometría conforme y los datos suministrados. Los patrones de comandos proceden de U3L3/U3L5, U3L7, el ejemplo docente de barra axial y los ejemplos APDL/PyMAPDL; se adaptaron a la bicapa 2D obligatoria. La opción ESOL de *GET fuerza resultados nodales basados en elementos seleccionados por material (consultar documentación oficial).

**No es la entrega final.** En el entorno donde se preparó este avance no estaba instalado `ansys.mapdl.core` ni se verificó un motor MAPDL. Se ejecutaron siete pruebas Python (cinco del profesor y dos de referencia), no simulaciones. El archivo `salidas/referencia_analitica.csv` contiene exclusivamente resultados analíticos. No se ha elegido la malla, ni se han generado resultados de MAPDL o figuras de simulación.

### Continuación en VS Code
Desde la carpeta raíz, con el entorno del laboratorio activo:

```powershell
python -m pytest -q
python src/verificar_instalacion.py
python src/ejecutar_apdl_base.py
python src/estudio.py --fase convergencia
```

Copie las rutas reales impresas por los dos lanzadores y ejecute (reemplace los nombres de carpeta):

```powershell
python src/postproceso.py --apdl salidas/apdl_FECHA --convergencia salidas/convergencia_FECHA
```

Revise `salidas/verificacion.csv`, `salidas/convergencia_cambios.csv`, los CSV de cada ejecución y la figura `informe/figures/convergencia.png`. La elección de malla depende de las evidencias reales; M2 es candidata, no una decisión tomada. Una vez elegida, sustituya MALLA por M1, M2 o M3 según justificación:

```powershell
python src/estudio.py --fase parametrico --malla MALLA
python src/postproceso.py --apdl salidas/apdl_FECHA --convergencia salidas/convergencia_FECHA --parametrico salidas/parametrico_FECHA
```

Se agrega el campo `resultante_N` al CSV y `FTOTAL` al JSON APDL para registrar la suma de las fuerzas aplicadas. El postproceso utiliza el criterio docente de equilibrio 0,1%, desplazamiento M2-M3 2% y tensiones M2-M3 5%; las comparaciones M1-M2 son informativas. Criterios propios propuestos, a confirmar por el equipo: equivalencia APDL-PyMAPDL con tolerancia absoluta 1e-6 en la unidad correspondiente más 1e-6 relativo; linealidad de carga 0,1%; para referencias casi nulas (magnitud <= 1e-8) tolerancia absoluta 1e-8 en la unidad original. El control de resultante nodal del postproceso usa 1e-8%. No se impone criterio de aceptación a la discrepancia con Euler-Bernoulli. Los casos fallidos conservan su estado y no se usan en curvas. Si falla una ejecución, no se deben afirmar equivalencia o convergencia.

Estado actualizado (11-12-2026): ejecución real en MAPDL
completada, equivalencia APDL-PyMAPDL comprobada,
malla M2 seleccionada, nueve casos paramétricos
ejecutados e informe técnico de tres páginas compilado.

Queda pendiente finalizar la documentación, registrar
la revisión cruzada, comprobar la reproducibilidad
del proyecto y preparar la entrega definitiva.


## Desarrollo de la evaluación

### Identificación

- Integrantes: Emilio Catalán Contreras y Agustín Román.
- Asignatura: Herramientas Computacionales para Ingeniería II.
- Evaluación: Hito 3, Unidad 3.
- Fecha: 11 de diciembre de 2026.

### Objetivo

Implementar y verificar un modelo de una viga compuesta
de madera y hormigón mediante APDL y PyMAPDL, estudiar
la convergencia de la malla y analizar la influencia de
la carga y del módulo de elasticidad del hormigón.

### Entorno utilizado

- Sistema operativo: Windows.
- Editor: Visual Studio Code.
- Python: 3.13.14.
- PyMAPDL: 0.74.1.
- MAPDL: 26.1.
- Pytest: 9.2.0.
- Licencia: Ansys Mechanical Enterprise Academic Student.
- Informe técnico: LaTeX mediante Overleaf.

### Procedimiento de ejecución

Desde la carpeta principal del proyecto, instalar las
dependencias mediante:

    python -m pip install -r requirements.txt

Ejecutar las pruebas automáticas:

    python -m pytest -v

Ejecutar el modelo base APDL:

    python src/ejecutar_apdl_base.py

Ejecutar el estudio de convergencia:

    python src/estudio.py --fase convergencia

Ejecutar el barrido paramétrico con la malla seleccionada:

    python src/estudio.py --fase parametrico --malla M2

Para reproducir el postprocesamiento de esta entrega:

    python src/postproceso.py --apdl salidas/apdl_20261211_000635_150829 --convergencia salidas/convergencia_20261211_000925_294088 --parametrico salidas/parametrico_20261211_001416_804026

En una nueva ejecución se deben utilizar los nombres
de las carpetas de resultados recién generadas.

### Resultados principales

- Pruebas automáticas aprobadas: 7 de 7.
- Controles numéricos aprobados: 82.
- Controles fallidos: 0.
- Comparaciones sin criterio de aceptación: 60.
- Casos paramétricos ejecutados correctamente: 9 de 9.
- Malla seleccionada: M2, con 1280 elementos.
- Desplazamiento central M2: -3.948547 mm.
- Reacciones verticales del caso base: aproximadamente
  20000 N en cada apoyo.
- Tensión longitudinal en madera M2: 1.465507 MPa.
- Tensión longitudinal en hormigón M2: -4.405954 MPa.

### Selección de la malla

Se seleccionó la malla M2 debido a que los cambios
respecto a M3 fueron de:

- Desplazamiento: 0.3939 %.
- Tensión en madera: 0.0268 %.
- Tensión en hormigón: 0.0264 %.

Estos valores cumplen los criterios de aceptación
establecidos en la consigna. Además, M2 utiliza un
75 % menos de elementos que M3.

### Archivos de resultados

- salidas/: resultados, registros y verificaciones.
- informe/figures/convergencia.png: gráfico de convergencia.
- informe/figures/sensibilidad.png: gráfico de sensibilidad.
- informe/main.tex: código fuente del informe.
- informe/referencias.bib: bibliografía.
- E03_U3_CatalanRoman.pdf: informe técnico compilado.

### Limitaciones

El modelo considera elasticidad lineal, pequeñas
deformaciones, unión perfecta entre materiales y
propiedades isotrópicas efectivas para la madera.

Los resultados permiten verificar la implementación
numérica y estudiar tendencias, pero no constituyen
una validación experimental ni una certificación de
seguridad estructural.

### Uso de inteligencia artificial

Se utilizó ChatGPT como apoyo para interpretar la
consigna, desarrollar y revisar el código, organizar
las verificaciones y redactar la documentación.

Los resultados numéricos se comprobaron mediante
ejecuciones reales de ANSYS MAPDL y pruebas automáticas.

El detalle de esta asistencia se registra en USO_IA.md.