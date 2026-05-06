# SERP Analyzer Skill

## Descripción Rápida

**serp-analyzer** es una skill especializada que analiza los resultados de Google (SERPs) para identificar exactamente dónde aparece un dominio específico en una búsqueda determinada.

Proporciona información completa incluyendo:
- ✅ Posiciones exactas
- ✅ URLs completas  
- ✅ Títulos y meta descripciones
- ✅ Estimaciones de tráfico (CTR)
- ✅ Análisis de autoridad y recomendaciones

## Características Principales

### 🎯 Análisis Preciso de Posiciones
Identifica todas las posiciones donde aparece un dominio en los top 30 resultados de Google.

### 📊 Datos Enriquecidos
Cada posición incluye:
- URL exacta de la página
- Título del resultado
- Meta descripción
- Estimación de CTR (Click-Through Rate)
- Nivel de autoridad relativa
- Valor potencial del clic

### 🧮 Estimaciones de Tráfico Inteligentes
Calcula el CTR potencial basado en posición usando datos públicos:
- Posición 1: 28-42% de clics
- Posición 2: 14-22% de clics
- Posición 3: 9-15% de clics
- Y así sucesivamente...

### 📈 Recomendaciones Accionables
Genera recomendaciones específicas basadas en:
- Posición actual
- CTR potencial
- Cobertura de palabra clave
- Análisis competitivo

## Casos de Uso

### 1. Monitoreo de Rankings
Verifica dónde aparecen tus URLs en Google para palabras clave importantes.

```
"¿Dónde aparece mi sitio en Google para 'marketing digital'?"
```

### 2. Investigación Competitiva
Analiza posiciones de competidores y entiendes la dificultad de la palabra clave.

```
"¿En qué posición está miecommerce.es en el SERP de 'comprar zapatos online'?"
```

### 3. Validación de Estrategia de Contenido
Verifica impacto de contenido nuevo en rankings.

```
"Después de publicar el artículo, ¿dónde posiciona para 'SEO técnico'?"
```

### 4. Due Diligence
Valida visibilidad de un sitio web antes de adquisición o inversión.

```
"¿Cuáles son los principales rankings de este dominio?"
```

## Instalación

### Requisitos
- Python 3.8+
- Acceso a firecrawl MCP
- Claude con acceso a skills

### Pasos

1. **Descargar la skill**
```bash
git clone https://github.com/tu-repo/serp-analyzer-skill.git
cd serp-analyzer-skill
```

2. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

3. **Registrar en Claude**
Copiar la carpeta `serp-analyzer-skill/` a tu directorio de skills de Claude.

4. **Verificar instalación**
```bash
python3 scripts/analyze_serp.py
```

## Uso Rápido

### Prompts Recomendados

**Análisis básico:**
```
"Analiza donde aparece example.com en Google para 'marketing digital' 
y dame todas sus posiciones con datos completos"
```

**Análisis competitivo:**
```
"Busca 'agencia marketing madrid' en Google. ¿Dónde aparece miagencia.es? 
¿Cómo se compara con los top 3?"
```

**Búsqueda local:**
```
"Verifica donde posiciona restaurante.com en Google para 
'restaurante italiano Barcelona' considerando la geolocalización"
```

## Estructura de Archivos

```
serp-analyzer-skill/
├── SKILL.md                          # Definición principal de la skill
├── test_cases.json                   # Casos de prueba
├── README.md                         # Este archivo
├── scripts/
│   └── analyze_serp.py              # Script principal de análisis
└── references/
    ├── usage_guide.md               # Guía completa de uso
    └── firecrawl_integration.md      # Detalles de integración
```

## Configuración

### Parámetros Configurables

```python
# En SKILL.md o scripts/analyze_serp.py

# Número de resultados a analizar
TOP_RESULTS = 30  # Top 30 de Google

# Idioma y país
LANGUAGE = "es"   # Español
COUNTRY = "es"    # España

# Timeout para firecrawl
FIRECRAWL_TIMEOUT = 30000  # 30 segundos
```

## API de la Skill

### Función Principal

```python
analyzer = SERPAnalyzer(
    search_query="marketing digital",
    target_domain="example.com"
)

# Analizar datos SERP
positions = analyzer.analyze_from_firecrawl_data(serp_data)

# Generar reporte
report = analyzer.generate_report()
```

### Métodos Disponibles

| Método | Descripción |
|--------|-------------|
| `analyze_from_firecrawl_data()` | Analizar resultados SERP |
| `generate_report()` | Generar reporte formateado |
| `match_domain()` | Verificar si URL pertenece al dominio |
| `calculate_ctr_estimate()` | Calcular CTR para posición |
| `estimate_authority()` | Estimar autoridad basada en posición |

## Ejemplos de Salida

### Reporte Formateado

```
======================================================================
ANÁLISIS SERP: SEO Barcelona
======================================================================

Dominio analizado: example.com
Fecha del análisis: 2026-05-06 21:46:58

RESULTADOS ENCONTRADOS
──────────────────────────────────────────────────────────────────────

📍 Posición 1
   ├─ Dominio: example.com
   ├─ URL: https://example.com/seo-barcelona
   ├─ Título: "SEO Barcelona - Posicionamiento Web"
   ├─ Descripción: "Servicio de SEO profesional en Barcelona..."
   ├─ CTR estimado: 28.0% - 42.0%
   ├─ Autoridad: Very High
   └─ Valor de clic: Critical - Top 3 visibility

📍 Posición 15
   ├─ Dominio: example.com
   ├─ URL: https://example.com/blog/guia-seo
   ├─ Título: "Blog: Guía SEO 2024"
   ├─ Descripción: "Guía completa de posicionamiento..."
   ├─ CTR estimado: 1.0% - 3.0%
   ├─ Autoridad: Medium
   └─ Valor de clic: Medium - Second page start

RESUMEN ESTADÍSTICO
──────────────────────────────────────────────────────────────────────

Total de posiciones encontradas: 2
Mejor posición: 1
Posición promedio: 8.0
CTR potencial combinado: 50.0%

RECOMENDACIONES
──────────────────────────────────────────────────────────────────────

1. ✓ Excelente posición. Enfocarse en mantener y mejorar E-E-A-T
2. ✓ CTR potencial significativo. Enfocarse en conversiones
3. ✓ Múltiples posiciones. Excelente cobertura de palabra clave

======================================================================
```

### JSON Estructurado

```json
{
  "search_query": "SEO Barcelona",
  "target_domain": "example.com",
  "analyzed_at": "2026-05-06T21:46:58.509440",
  "positions_found": [
    {
      "position": 1,
      "url": "https://example.com/seo-barcelona",
      "domain": "example.com",
      "title": "SEO Barcelona - Posicionamiento Web",
      "description": "Servicio de SEO profesional en Barcelona...",
      "ctr_min_percent": 28.0,
      "ctr_max_percent": 42.0,
      "authority": "Very High",
      "click_value": "Critical - Top 3 visibility"
    }
  ],
  "summary": {
    "total_positions": 1,
    "best_position": 1,
    "avg_position": 1.0
  }
}
```

## Limitaciones Conocidas

1. **Personalización de Google**: Los resultados varían por ubicación, historial y dispositivo
2. **Dynamismo**: SERPs cambian constantemente con A/B testing de Google
3. **Rate Limiting**: Google limita número de búsquedas desde mismo IP
4. **Datos de Tráfico**: CTR estimado es promedio, no dato real
5. **Sin Histórico**: Proporciona snapshot del momento, no serie temporal

## Troubleshooting

### "Google está bloqueando"
- Espera 24 horas
- Usa proxy/VPN
- Reduce frecuencia de búsquedas

### "No encuentra el dominio"
- Verifica nombre de dominio
- Comprueba que está indexado en Google
- Intenta con palabra clave más relevante

### "Resultados incompletos"
- Aumenta timeout de firecrawl
- Habilita JavaScript rendering
- Verifica que el selector CSS es correcto

## Roadmap Futuro

- [ ] Histórico de posiciones (tracking temporal)
- [ ] Análisis de múltiples países/idiomas simultáneamente
- [ ] Integración con Google Search Console
- [ ] Featured snippet detection
- [ ] Análisis automático de gap de contenido
- [ ] Alertas de cambios significativos
- [ ] Exportación a Google Sheets

## Contribuir

¿Quieres mejorar la skill? Las contribuciones son bienvenidas!

1. Fork el repositorio
2. Crea rama (`git checkout -b feature/mejora`)
3. Commit cambios (`git commit -am 'Añade mejora'`)
4. Push a rama (`git push origin feature/mejora`)
5. Abre Pull Request

## Licencia

MIT License - Ver archivo LICENSE

## Soporte

- 📧 Email: support@example.com
- 💬 Discord: [link a servidor]
- 📖 Documentación: [link a docs]
- 🐛 Issues: [link a issues]

## Agradecimientos

- Firecrawl por el increíble motor de scraping
- Google por el SERP API (indirectamente)
- Comunidad SEO por los datos de CTR

---

**Creada con ❤️ para analistas SEO y especialistas en marketing digital**
