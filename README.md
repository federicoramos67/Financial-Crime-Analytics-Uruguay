# Financial Crime Analytics | Uruguay

**Inteligencia financiera y respuesta judicial · 2021–2025**

¿Qué cambia cuando aumentan los reportes de operaciones sospechosas, pero disminuyen las remisiones a Fiscalía? Este estudio examina cifras oficiales uruguayas sin confundir una alerta con un delito probado.

![Evolución de reportes y remisiones](assets/01-reportes-remisiones.png)

Los reportes pasaron de **816 a 1.080 (+32,35%)** entre 2021 y 2025; los casos remitidos pasaron de **22 a 8 (−63,64%)**. El contraste invita a investigar cambios en volumen, composición y criterios de procesamiento, pero los totales no permiten atribuir causalidad ni medir eficiencia sin información longitudinal.

![Personas condenadas](assets/02-condenas.png)

En 2025 se registraron **13 personas condenadas**, frente a 3 en 2021. Es otro tipo de unidad estadística y no puede asociarse directamente a los reportes de ese año. Las cifras pueden sufrir revisiones judiciales.

![Definiciones de los indicadores](assets/03-definiciones.png)

La diferencia entre 1.080 y 1.086 no es un error: la segunda cifra incluye investigaciones de oficio. La reconciliación de ambas fuentes evita comparaciones engañosas.

## Reproducibilidad

- [CSV transcrito de fuentes oficiales](data/indicadores.csv) · [Fuentes y tablas exactas](data/FUENTES.md) · [Resultados calculados](resultados.json)
- [Código de análisis](analizar.py) · [Pruebas](test_analizar.py) · [Código de gráficos](generar_visuales.py)

```sh
python -m unittest -v
python analizar.py
python -m pip install -r requirements.txt
python generar_visuales.py
```

No se usan datos sintéticos como evidencia. Este análisis no identifica personas ni transacciones concretas, y tampoco constituye una atribución de delitos. Las cinco anualidades presentan flujos independientes; no se calcula una tasa de condena por ROS.

### Serie

Parte de una serie de análisis de datos públicos uruguayos. Estudio complementario: [Análisis PEP Uruguay](https://github.com/federicoramos67/Analisis-PEP-Uruguay).

### Autor

Federico Ramos · [GitHub](https://github.com/federicoramos67)
