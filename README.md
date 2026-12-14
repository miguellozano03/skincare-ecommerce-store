# Skincare and Beauty E-Commerce Analysis / Análisis de E-Commerce de Cuidado de la Piel y Belleza

[English](#english-version) | [Español](#versión-en-español)

---

## English Version

### Project Overview
Interactive business intelligence dashboard focused on analyzing sales, units sold, and profitability in a skincare and beauty e-commerce operation during the **2020–2023** period. It is designed to answer key business questions regarding segment and market profitability, seasonality, and performance by category and subcategory.

### Dashboard

![Dashboard](powerbi/skincare_ecommerce_dashboard.jpg)

### Key KPIs (Overview)
- **Total Quantity:** 278K units sold.
- **Total Sales:** $6.52M in total sales.
- **Total Profit:** $1.07M in net profit.
- **Approximate Profit Margin:** ~16.4% of total sales.

### Key Findings
- **Profitability concentrated by segment and market:**
  - The **Corporate** segment leads profit with **$608.52K**, followed by **Consumer** (**$365.38K**) and **Self-Employed** (**$91.51K**).
  - **Europe** stands out among top markets with **$331.64K** in the inspected data point, ahead of **Asia Pacific**, **USCA**, **LATAM** (**$216.04K**), and **Africa** (**$66.21K**).
- **Seasonality in units sold:**
  - Monthly volume shows a noticeable rebound starting in May–June (21K to 28K), a dip in July (18K), and a strong second half with peaks in September (32K), November (34K), and December (35K).
- **Volume vs. profitability by category and subcategory:**
  - **Body care** is the top-selling category in units (**113K**), followed by **Home and Accessories** (**53K**) and **Make up** (**48K**).
  - Among visible subcategories, **Nail Care Products** ($787,587.00 in sales; $223,684.09 in profit) and **Eye Shadows And Pencils** ($604,511.00 in sales; $203,809.91 in profit) drive high profitability, whereas **Brushes And Applicators** (-$21,710.61), **Body Moisturizers** (-$18,237.92), and **Accessories** (-$4,099.50) show negative profit.

### Business Questions & Answers

#### 1. What were the most profitable segments from 2020 to 2023?
Among **Corporate**, **Consumer**, and **Self-Employed**, the most profitable segments were **Corporate** ($608.52K) and **Consumer** ($365.38K), accounting together for over 90% of total profit.

#### 2. What were the most profitable markets from 2020 to 2023?
**Europe** and **Asia Pacific** lead the most profitable markets in the overview, followed by **USCA**, **LATAM** ($216.04K), and **Africa** ($66.21K).

#### 3. Which categories are the best sellers and how do subcategories perform?
The categories with the highest unit volume are **Body care** (113K), **Home and Accessories** (53K), and **Make up** (48K). At the subcategory level, **Nail Care Products** and **Eye Shadows And Pencils** stand out in sales and profit, while subcategories such as **Accessories**, **Brushes And Applicators**, and **Body Moisturizers** require cost or pricing review due to showing losses in the table.

#### 4. Which months concentrate the highest sales volume?
The monthly trend reaches its highest levels in **September (32K)**, **November (34K)**, and **December (35K)**, marking strong seasonality toward the end of the year.

### Business Recommendations
- **Audit loss-making subcategories:** Review unit costs, discounts, or logistics in *Brushes And Applicators*, *Body Moisturizers*, and *Accessories*.
- **Plan inventory for demand peaks:** Anticipate stock for June and the September–December window.
- **Scale leading segments and markets:** Strengthen commercial strategies in *Corporate*, *Consumer*, and top-contributing markets.

### 🛠️ Repository Structure
- `dataset/` — Dataset in xlsx and csv formats.
- `notebooks/` — Used for data exploration.
- `scripts/` — Helper function to convert Excel to CSV in order to load it faster in pandas.
- `dashboard/` — Dashboard file and screenshots.
- `README.md` — Project documentation.

---

## Versión en Español

### Resumen del proyecto
Dashboard interactivo de inteligencia de negocios enfocado en el análisis de ventas, unidades vendidas y rentabilidad en un e-commerce de cuidado de la piel y belleza durante el periodo **2020–2023**. Busca responder preguntas clave de negocio sobre rentabilidad por segmento y mercado, estacionalidad y rendimiento por categoría y subcategoría.

### Dashboard

![Dashboard](powerbi/skincare_ecommerce_dashboard.jpg)

### KPIs principales (Vista general)
- **Total Quantity:** 278K unidades vendidas.
- **Total Sales:** $6,52M en ventas totales.
- **Total Profit:** $1,07M de utilidad neta.
- **Margen de utilidad aproximado:** ~16,4% sobre las ventas totales.

### Hallazgos clave
- **Rentabilidad concentrada por segmento y mercado:**
  - El segmento **Corporate** lidera la utilidad con **$608,52K**, seguido por **Consumer** (**$365,38K**) y **Self-Employed** (**$91,51K**).
  - **Europe** destaca entre los mercados principales con **$331,64K** en el dato inspeccionado, por delante de **Asia Pacific**, **USCA**, **LATAM** (**$216,04K**) y **Africa** (**$66,21K**).
- **Estacionalidad en las unidades vendidas:**
  - El volumen mensual muestra un repunte notable a partir de mayo–junio (21K a 28K), un descenso en julio (18K) y un cierre fuerte en el segundo semestre con picos en septiembre (32K), noviembre (34K) y diciembre (35K).
- **Volumen vs. rentabilidad por categoría y subcategoría:**
  - **Body care** es la categoría más vendida en unidades (**113K**), seguida por **Home and Accessories** (**53K**) y **Make up** (**48K**).
  - En las subcategorías visibles, **Nail Care Products** ($787.587,00 en ventas; $223.684,09 de profit) y **Eye Shadows And Pencils** ($604.511,00 en ventas; $203.809,91 de profit) aportan alta rentabilidad, mientras que **Brushes And Applicators** (-$21.710,61), **Body Moisturizers** (-$18.237,92) y **Accessories** (-$4.099,50) presentan utilidad negativa.

### Preguntas de negocio y respuestas

#### 1. ¿Cuáles fueron los segmentos más rentables de 2020 a 2023?
Entre **Corporate**, **Consumer** y **Self-Employed**, los más rentables fueron **Corporate** ($608,52K) y **Consumer** ($365,38K), concentrando entre ambos más del 90% de la utilidad total.

#### 2. ¿Cuáles fueron los mercados más rentables de 2020 a 2023?
**Europe** y **Asia Pacific** encabezan los mercados más rentables en la vista general, seguidos de **USCA**, **LATAM** ($216,04K) y **Africa** ($66,21K).

#### 3. ¿Cuáles son las categorías más vendidas y cómo se comportan las subcategorías?
Las categorías con mayor volumen de unidades son **Body care** (113K), **Home and Accessories** (53K) y **Make up** (48K). A nivel de subcategoría, destacan en ventas/utilidad **Nail Care Products** y **Eye Shadows And Pencils**, mientras que subcategorías como **Accessories**, **Brushes And Applicators** y **Body Moisturizers** requieren revisión de costos o precios por mostrar pérdidas en la tabla.

#### 4. ¿En qué meses se concentra el mayor volumen de ventas?
La tendencia mensual alcanza sus mayores niveles en **septiembre (32K)**, **noviembre (34K)** y **diciembre (35K)**, marcando una fuerte estacionalidad hacia el cierre del año.

### Recomendaciones de negocio
- **Auditar subcategorías en pérdida:** Revisar costos unitarios, descuentos o logística en *Brushes And Applicators*, *Body Moisturizers* y *Accessories*.
- **Planificar inventario para picos de demanda:** Anticipar stock para junio y el tramo septiembre–diciembre.
- **Potenciar segmentos y mercados líderes:** Reforzar estrategias comerciales en *Corporate*, *Consumer* y los mercados de mayor aporte.

### 🛠️ Estructura del repositorio
- `dataset/` — Dataset en xlsx y csv.
- `notebooks/` — Utilizados para la exploración de datos.
- `scripts/` — Función auxiliar para convertir el excel en csv con el fin de cargarlo más rápido en pandas.
- `dashboard/` — Archivo del dashboard y capturas de pantalla.
- `README.md` — Documentación del proyecto.
