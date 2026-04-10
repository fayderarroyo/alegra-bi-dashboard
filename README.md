# 📊 Alegra BI Challenge: El Largo Camino hacia la Paridad

Este proyecto es una plataforma interactiva de Business Intelligence diseñada para analizar la representación femenina en parlamentos nacionales a nivel global. El objetivo es proporcionar una herramienta de toma de decisiones que utilice el **Data Storytelling** para resaltar brechas y oportunidades de mejora hacia la paridad de género.

## 🚀 Tecnologías Utilizadas

El desarrollo se realizó integrando un stack moderno de análisis de datos:

*   **Python 3.10+**: Lenguaje principal de procesamiento.
*   **Streamlit**: Framework utilizado para la creación de la interfaz de usuario tipo SaaS.
*   **Pandas**: Biblioteca fundamental para la limpieza, transformación y análisis de los datos.
*   **Plotly & Plotly Express**: Utilizados para las visualizaciones interactivas (gráficos de tendencia, mapas y barras).
*   **Scikit-Learn**: Implementación de un modelo de **Regresión Lineal** para predecir el año estimado de paridad basado en tendencias históricas.

## 📂 Origen de los Datos

Los datos utilizados en este tablero provienen de fuentes oficiales y confiables:

1.  **Dataset Principal**: `Viz5_August_Female_Political_Representation.csv`.
2.  **Fuente Original**: Datos abiertos del **Banco Mundial (World Bank)**.
3.  **Indicador**: `SG.GEN.PARL.ZS` (Proportion of seats held by women in national parliaments %).
4.  **Cobertura**: Histórico desde 1997 hasta 2019 para más de 200 países y regiones agregadas.

## 🌐 APIs e Integraciones Externas

Para elevar la experiencia de usuario y el nivel de detalle, se integraron las siguientes APIs:

*   **FlagCDN**: API utilizada para la obtención dinámica de banderas de países mediante códigos ISO 3166-1 alpha-2.
    *   *Uso*: `https://flagcdn.com/w80/{iso2}.png`
*   **Plotly Choropleth**: Motor de mapas geográficos integrado para la visualización de la distribución regional.

## 🧠 Características Principales

*   **Análisis 360° por País**: Selector interactivo que actualiza instantáneamente KPIs, mapas y tendencias.
*   **Benchmarking Regional y Global**: Comparativas automáticas del país seleccionado frente a su región y el promedio mundial.
*   **Algoritmo de Predicción**: 
    *   Si la tendencia es positiva, el sistema calcula el año estimado de llegada al 50% de paridad.
    *   Si la tendencia es negativa, el sistema activa una **Alerta de Retroceso** y cambia el diagnóstico estratégico.
*   **Diseño SaaS Premium**: Implementado con estilos avanzados de CSS para lograr un efecto moderno, limpio y profesional.

## 👤 Autor

**Fayder Arroyo** — Data & BI · Innovación Tecnológica

---
*Desarrollado con pasión para el proceso de selección de Alegra.*
