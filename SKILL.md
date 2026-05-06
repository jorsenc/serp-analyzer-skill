---
name: serp-analyzer
description: Skill especializado en análisis de resultados SERP de Google. Usa firecrawl para extraer y analizar los resultados orgánicos de una búsqueda determinada, identificando las posiciones exactas donde aparece un dominio específico junto con URL, título, descripción y estimaciones de tráfico. Úsalo siempre que el usuario mencione "analizar SERP", "verificar ranking", "posición en Google", "encontrar dominio en resultados de búsqueda", "rankings", "análisis de resultados de búsqueda", "Share of Voice", "monitor de posiciones", o cuando necesite investigar dónde aparece un sitio web en los resultados de Google para una palabra clave específica.
---

# SERP Analyzer: Análisis Completo de Resultados de Google

## Descripción General

Esta skill permite analizar los resultados orgánicos de Google para cualquier búsqueda, identificando exactamente dónde aparece un dominio específico. Proporciona información detallada incluyendo posición, URL exacta, título, meta descripción y estimaciones de tráfico basadas en datos públicos.

## Flujo de Trabajo

### 1. Captura de Entrada del Usuario

Necesitas dos elementos clave:
- **Palabra clave / búsqueda**: La consulta que deseas analizar en Google
- **Dominio objetivo**: El sitio web cuyas posiciones quieres verificar

**Ejemplo de entrada esperada**:
- "Analiza dónde aparece example.com en Google para 'marketing digital'"
- "Quiero ver qué posiciones tiene mi-sitio.es para 'SEO Madrid'"

### 2. Extracción de Resultados SERP con Firecrawl

El proceso utiliza firecrawl MCP para:

1. **Construir la URL de búsqueda**: `https://www.google.com/search?q=[búsqueda]`
2. **Scraping de resultados**: Firecrawl extrae los primeros 20-30 resultados orgánicos (excluyendo anuncios)
3. **Parsing de datos**: Se extraen los siguientes campos de cada resultado:
   - Posición (1-30)
   - Dominio
   - URL completa
   - Título (h3 del resultado)
   - Meta descripción
   - Favicon/tipo de resultado (sitio web, noticia, etc.)

### 3. Análisis y Filtrado por Dominio

Después de obtener todos los resultados:

1. **Identificar coincidencias**: Buscar todas las URLs del dominio objetivo
2. **Mapear posiciones**: Listar cada posición donde aparece el dominio
3. **Variaciones de dominio**: Considerar:
   - Dominio exacto (example.com)
   - Subdominio (blog.example.com)
   - Variaciones con/sin www
   - Variaciones con/sin https

### 4. Enriquecimiento de Datos

Para cada resultado encontrado, complementar con:

**Estimación de Tráfico**:
- Basarse en la posición (posiciones top 3 reciben ~40-50% de clics)
- Considerar volumen de búsqueda relativo
- Calcular CTR estimado según posición:
  - Posición 1: 30-40%
  - Posición 2: 15-20%
  - Posición 3: 10-15%
  - Posición 4-10: 5-10% decreciente
  - Posición 11-20: 1-3%
  - Posición 21-30: <1%

**Contexto de Búsqueda**:
- Intención de búsqueda (informacional, comercial, transaccional)
- Número total de resultados (si es accesible)
- Presencia de featured snippets
- Presencia de anuncios pagados

### 5. Salida Estructurada

Formato de respuesta recomendado:

```
ANÁLISIS SERP: [búsqueda]
Dominio analizado: [dominio]
Fecha del análisis: [fecha]

RESULTADOS ENCONTRADOS:
─────────────────────

Posición 3
├─ Dominio: example.com
├─ URL: https://example.com/articulo-seo
├─ Título: "Guía Completa de SEO para 2024"
├─ Descripción: "Aprende las mejores prácticas de SEO..."
├─ Tráfico estimado: 8-12% de los clics para esta búsqueda
└─ Autoridad relativa: High (posición top 5)

Posición 15
├─ Dominio: example.com/blog
├─ URL: https://example.com/blog/palabras-clave
├─ Título: "Cómo elegir palabras clave..."
├─ Descripción: "La selección correcta de palabras..."
├─ Tráfico estimado: 1-2% de los clics para esta búsqueda
└─ Autoridad relativa: Medium

RESUMEN:
─────────────────────
Total de posiciones encontradas: 2
Mejor posición: 3
Posición promedio: 9
Tráfico potencial combinado: ~10-14% de todos los clics
Oportunidad de mejora: Hay 12 dominios compitiendo mejor
```

## Variaciones y Casos Especiales

### Búsquedas con Geolocalización
Si la búsqueda incluye ubicación (ej: "SEO Barcelona"):
- Google puede devolver resultados geo-específicos
- Considerar local packs si aplica
- Señalar si hay resultados locales vs globales

### Featured Snippets
Si el dominio aparece en featured snippet:
- Marcar explícitamente posición 0
- Indicar que posiblemente reciba CTR adicional
- Mostrar el contenido del snippet

### Cambios de Algoritmo
Si notas variaciones en posiciones:
- Investigar recientes actualizaciones de Google
- Comparar con búsquedas relacionadas
- Sugerir análisis de contenido competidor

## Herramientas y Dependencias

- **Firecrawl MCP**: Para scraping de resultados SERP
- **Parámetros de firecrawl**:
  - `waitFor`: esperar DOM completo
  - `onlyMainContent`: extraer solo contenido principal
  - `formats`: usar markdown para mejor parseo

## Limitaciones y Consideraciones

1. **User-Agent**: Google puede detectar bots. Firecrawl maneja esto automáticamente.
2. **Rate Limiting**: No hacer múltiples búsquedas muy rápido del mismo IP
3. **Resultados dinámicos**: Algunos resultados pueden cargarse con JavaScript
4. **Personalización**: Google personaliza resultados por:
   - Historial de búsqueda
   - Ubicación
   - Dispositivo
   - Idioma
5. **Datos de tráfico**: Son estimaciones basadas en modelos públicos, no datos reales

## Optimizaciones Futuras

- [ ] Comparar SERPs en diferentes países/idiomas
- [ ] Histórico de cambios de posición
- [ ] Análisis de competidores cruzados
- [ ] Integración con datos de Search Console
- [ ] Detección automática de cambios de algoritmo

## Notas Técnicas

**Construcción de búsqueda**:
```
Base: https://www.google.com/search
Parámetros:
- q: [búsqueda URL-encoded]
- hl: idioma (es para español)
- gl: país (es para España)
- start: 0 (página 1), 10 (página 2), 20 (página 3)
```

**Selectores CSS para scraping**:
- Contenedor de resultado: `.MjjYud` o `.g`
- Título: `h3`
- URL/dominio: `.tjvcx` o dentro de `a[href]`
- Descripción: `.VwiC3b` o `span[data-scs="..."]`

**Manejo de excepciones**:
- Si Google bloquea la búsqueda: informar al usuario
- Si no hay resultados: verificar palabra clave
- Si el dominio no aparece: confirmar búsqueda relevante
