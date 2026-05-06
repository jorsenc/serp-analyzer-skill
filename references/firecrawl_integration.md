# Integración SERP Analyzer con Firecrawl MCP

## Descripción General

La skill **serp-analyzer** utiliza **firecrawl MCP** como el motor de scraping para extraer datos de Google SERPs.

## Arquitectura de Integración

```
┌─────────────────────────────────────────────────────────┐
│  Usuario solicita análisis SERP                         │
│  "¿Dónde aparece example.com en Google para 'SEO'?"    │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│  SERP Analyzer Skill                                    │
│  1. Parsea entrada (keyword + dominio)                 │
│  2. Construye URL de búsqueda                          │
│  3. Delega scraping a firecrawl                        │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│  Firecrawl MCP                                          │
│  - Ejecuta búsqueda en Google                          │
│  - Gestiona headers y user-agents                      │
│  - Maneja JavaScript rendering                        │
│  - Evita bloqueos                                      │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│  Google SERP Results                                    │
│  (HTML con resultados orgánicos)                        │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│  SERP Analyzer Parser                                   │
│  1. Extrae datos de HTML                              │
│  2. Identifica dominio objetivo                        │
│  3. Calcula métricas                                  │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│  Reporte Estructurado                                   │
│  - Posiciones encontradas                             │
│  - URLs exactas                                       │
│  - Títulos y descripciones                            │
│  - CTR estimado                                       │
│  - Recomendaciones                                    │
└─────────────────────────────────────────────────────────┘
```

## Flujo de Ejecución

### Paso 1: Construcción de la Solicitud

```python
# Entrada del usuario
keyword = "SEO Barcelona"
target_domain = "example.com"

# Construcción de URL de búsqueda
search_url = "https://www.google.com/search"
params = {
    "q": keyword,           # La búsqueda
    "hl": "es",            # Idioma (español)
    "gl": "es",            # País (España)
    "start": 0             # Página 1
}
full_url = f"{search_url}?q={urllib.parse.quote(keyword)}&hl=es&gl=es"
```

### Paso 2: Invocación de Firecrawl

```python
# Llamada a firecrawl MCP
firecrawl_request = {
    "url": full_url,
    "options": {
        "formats": ["markdown", "structured"],
        "onlyMainContent": True,
        "waitFor": ".MjjYud",  # Selector del resultado
        "timeout": 30000,
        "headers": {
            "Accept-Language": "es-ES,es;q=0.9"
        }
    }
}

# Firecrawl retorna:
response = {
    "status": "success",
    "data": {
        "markdown": "...",
        "structured": {
            "results": [
                {
                    "position": 1,
                    "title": "...",
                    "url": "...",
                    "description": "..."
                },
                # ... más resultados
            ]
        }
    }
}
```

### Paso 3: Parsing y Análisis

```python
# Procesar resultados de firecrawl
results = response["data"]["structured"]["results"]

# Filtrar por dominio objetivo
matching_positions = [
    r for r in results 
    if normalize_domain(r["url"]) == target_domain
]

# Calcular métricas
for pos in matching_positions:
    pos["ctr_estimate"] = calculate_ctr(pos["position"])
    pos["authority"] = estimate_authority(pos["position"])
```

### Paso 4: Generación de Reporte

```python
# Crear reporte estructurado
report = {
    "search_query": keyword,
    "target_domain": target_domain,
    "positions_found": matching_positions,
    "summary": {
        "total_positions": len(matching_positions),
        "best_position": min([p["position"] for p in matching_positions]),
        "avg_position": calculate_avg(matching_positions),
        "total_ctr_potential": sum([p["ctr_estimate"] for p in matching_positions])
    },
    "recommendations": generate_recommendations(matching_positions)
}
```

## Configuración de Firecrawl para SERPs

### Parámetros Recomendados

```json
{
  "firecrawl_options": {
    "formats": ["markdown", "structured"],
    "onlyMainContent": true,
    "waitFor": ".MjjYud",
    "timeout": 30000,
    "headers": {
      "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
      "Accept-Language": "es-ES,es;q=0.9",
      "Accept": "text/html,application/xhtml+xml",
      "Accept-Encoding": "gzip, deflate, br",
      "DNT": "1",
      "Connection": "keep-alive",
      "Upgrade-Insecure-Requests": "1"
    },
    "remove_scripts": false,
    "javascript_enabled": true,
    "wait_after_load": 2000
  }
}
```

### Manejo de Selectores

**Google actualiza constantemente sus selectores**, por lo que es importante mantener una lista de alternativas:

```python
GOOGLE_SELECTORS = {
    "result_container": [".MjjYud", ".g", ".Gvvjf"],
    "title": ["h3.LC20lb", "h3", "div[data-sokoban-container]"],
    "url": [".tjvcx", "cite", "a[href] > cite"],
    "description": [".VwiC3b", ".s", "span.DKV0qf"],
    "position": None  # Calculado por índice
}
```

## Manejo de Casos Especiales

### 1. Google bloquea o limita resultados

```python
if response.get("status") == "blocked":
    return {
        "error": "Google está limitando acceso",
        "recommendation": "Espera 24 horas o considera usar VPN",
        "retry_after": "24h"
    }
```

### 2. Búsqueda sin resultados

```python
if len(results) == 0:
    return {
        "status": "no_results",
        "message": "Búsqueda no devolvió resultados",
        "possible_reasons": [
            "Palabra clave muy específica",
            "Dominio nuevo sin indexación",
            "Actualización reciente de Google"
        ]
    }
```

### 3. Dominio no aparece en top 30

```python
if len(matching_positions) == 0:
    return {
        "status": "no_positions",
        "message": f"'{target_domain}' no aparece en top 30 resultados",
        "recommendations": [
            "Verificar que el dominio es correcto",
            "Analizar relevancia del contenido",
            "Revisar indexación en Google Search Console",
            "Considerar palabra clave alternativa"
        ]
    }
```

### 4. Featured Snippet

Si el dominio tiene featured snippet:

```python
if result.get("is_featured_snippet"):
    result["position"] = 0  # Posición especial
    result["ctr_estimate"] = 0.08  # Adicional al resultado natural
    result["note"] = "Ocupando featured snippet en posición 0"
```

### 5. Variaciones de subdominio

```python
# Considerar como match:
# - example.com
# - www.example.com
# - blog.example.com
# - api.example.com

SUBDOMAIN_VARIANTS = [
    target_domain,
    f"www.{target_domain}",
    "**." + target_domain  # Cualquier subdominio
]

matches = [
    r for r in results 
    if any(v in normalize_domain(r["url"]) for v in SUBDOMAIN_VARIANTS)
]
```

## Rate Limiting y Politica de Uso

### Recomendaciones

- **Máximo**: 20 búsquedas por hora desde el mismo IP
- **Espacio**: Mínimo 3 segundos entre búsquedas
- **Dominios**: No hacer múltiples búsquedas del mismo dominio consecutivas

```python
import time
from functools import wraps

def rate_limited(max_calls_per_hour=20):
    """Decorator para limitar rate"""
    def decorator(func):
        last_called = [0.0]
        def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            min_interval = 3600.0 / max_calls_per_hour
            if elapsed < min_interval:
                time.sleep(min_interval - elapsed)
            result = func(*args, **kwargs)
            last_called[0] = time.time()
            return result
        return wrapper
    return decorator

@rate_limited(max_calls_per_hour=20)
def analyze_serp(keyword, domain):
    # Lógica de análisis
    pass
```

## Validación de Datos

### Checklist de Validación

```python
def validate_serp_result(result: dict) -> bool:
    """Validar que un resultado SERP es válido"""
    
    required_fields = ["position", "url", "title"]
    
    # 1. Campos requeridos
    if not all(field in result for field in required_fields):
        return False
    
    # 2. Posición debe ser número positivo
    if not isinstance(result["position"], int) or result["position"] < 1:
        return False
    
    # 3. URL debe ser válida
    try:
        urllib.parse.urlparse(result["url"])
    except:
        return False
    
    # 4. Título no debe estar vacío
    if not result["title"] or len(result["title"]) < 5:
        return False
    
    # 5. No debe contener patrones de spam
    spam_patterns = ["click here", "viagra", "casino"]
    if any(p in result["title"].lower() for p in spam_patterns):
        return False
    
    return True
```

## Debugging y Troubleshooting

### Habilitar logs detallados

```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug(f"Realizando búsqueda: {keyword}")
logger.debug(f"URL de búsqueda: {search_url}")
logger.debug(f"Respuesta de firecrawl: {response}")
logger.debug(f"Posiciones encontradas: {matching_positions}")
```

### Problemas Comunes

| Problema | Causa | Solución |
|----------|-------|----------|
| "Google está bloqueando" | Demasiadas solicitudes | Esperar 24h, usar proxy |
| "No encuentra selectores" | Google cambió diseño | Actualizar selectores CSS |
| "Resultados incompletos" | JavaScript no rendiriza | Aumentar timeout |
| "Dominio no aparece" | Keyword irrelevante | Verificar relevancia |
| "URLs incorrectas" | Parsing defectuoso | Revisar parseado HTML |

## Monitoreo y Métricas

### Métricas a Trackear

```python
metrics = {
    "total_searches": 0,
    "successful_searches": 0,
    "failed_searches": 0,
    "avg_response_time": 0,
    "avg_results_per_search": 0,
    "domains_found_percentage": 0,
    "cache_hits": 0,
    "errors": {
        "google_blocked": 0,
        "invalid_response": 0,
        "parsing_error": 0,
        "timeout": 0
    }
}
```

### Dashboard Recomendado

```
📊 SERP Analyzer Metrics
─────────────────────────────────
Búsquedas totales: 1,250
Exitosas: 1,200 (96%)
Fallidas: 50 (4%)

Tiempo promedio: 2.3s
Resultados por búsqueda: 27.4
Dominios encontrados: 89.2%

Últimos 7 días: ↑ +12% búsquedas
```

## API de Firecrawl MCP

### Métodos Disponibles

```python
# Scraping básico
firecrawl.scrape(url, options)

# Crawling de sitio
firecrawl.crawl(url, options)

# Extracción de datos
firecrawl.extract(url, prompt)

# Búsqueda
firecrawl.search(query)

# Interacción
firecrawl.interact(url, action)
```

### Documentación Oficial

- [Firecrawl MCP GitHub](https://github.com/firecrawl-dev/firecrawl)
- [Documentación de API](https://docs.firecrawl.dev)
- [Ejemplos de uso](https://docs.firecrawl.dev/examples)
