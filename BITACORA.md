# Bitácora

| Fecha | Predicción / decisión | Cambio | Prueba y evidencia | Commit |
|---|---|---|---|---|
| 10-12-2026 | Referencia de viga bicapa: flecha 3,8297 mm; RA=RB=20000 N | Bloques mecánicos y referencia completados; postproceso preparado | 7 pruebas Python aprobadas, sin ejecución MAPDL | Pendiente |
| 11-12-2026 | Comprobar disponibilidad de MAPDL | Instalación de dependencias y conexión con el motor | PyMAPDL 0.74.1 y MAPDL 26.1 funcionando | Pendiente |
| 11-12-2026 | Verificar el modelo base | Ejecución del modelo APDL con malla M1 | Desplazamiento central de -3,930829 mm y reacciones de 20000 N aproximadamente | Pendiente |
| 11-12-2026 | Comprobar equivalencia APDL-PyMAPDL | Ejecución del mismo modelo mediante PyMAPDL | Los cinco resultados comparados cumplen la tolerancia establecida | Pendiente |
| 11-12-2026 | Seleccionar una malla adecuada | Ejecución de M1, M2 y M3 | Cambios M2-M3: desplazamiento 0,3939 %, tensión madera 0,0268 % y tensión hormigón 0,0264 % | Pendiente |
| 11-12-2026 | Utilizar M2 para reducir el costo computacional | Selección de 1280 elementos para el barrido | Cumplimiento de los criterios docentes y 75 % menos elementos que M3 | Pendiente |
| 11-12-2026 | Una mayor carga aumenta la flecha y una mayor rigidez la disminuye | Ejecución de las nueve combinaciones paramétricas | 9 casos ejecutados correctamente | Pendiente |
| 11-12-2026 | Comprobar los resultados numéricos | Ejecución del postproceso y generación de gráficos | 82 controles aprobados, 0 fallidos y 60 comparaciones sin criterio de aceptación | Pendiente |
| 11-12-2026 | Documentar los resultados y sus limitaciones | Elaboración del informe LaTeX y actualización del README | Informe compilado en Overleaf con tres páginas | Pendiente |
## Contribuciones de los integrantes

### Emilio Catalán Contreras

- Configuración del entorno de trabajo en VS Code.
- Ejecución de las simulaciones APDL y PyMAPDL.
- Comprobación de los resultados numéricos.
- Estudio de convergencia y sensibilidad.
- Preparación del informe técnico y documentación.

### Agustín Román

- Revisión de la referencia analítica de Euler-Bernoulli.
- Análisis de los resultados de convergencia de las mallas.
- Revisión de la selección de la malla M2.
- Interpretación de los resultados del estudio paramétrico.
- Revisión de las conclusiones del informe técnico.

## Propuesta de revisión cruzada

- Responsable: Agustín Román.
- Aspecto revisable: justificación de la selección de M2.
- Observación técnica: comparar los resultados de M2
  y M3 considerando los criterios de aceptación.
- Evidencia: los cambios porcentuales son inferiores
  a los límites establecidos por el profesor.
- Conclusión técnica: M2 permite obtener resultados
  adecuados utilizando un 75 % menos de elementos
  que M3.