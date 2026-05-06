# Resumen de Skill: serp-analyzer

## 🎯 Propósito

Analizar resultados de Google (SERPs) para identificar posiciones exactas de un dominio objetivo en búsquedas específicas.

## 📋 Metadata

- **Nombre**: serp-analyzer
- **Versión**: 1.0
- **Categoría**: SEO / Search Analytics
- **Motor de scraping**: Firecrawl MCP
- **Idioma**: Python 3.8+
- **Licencia**: MIT

## ✨ Características Principales

### 1. Análisis SERP Completo
- Extrae top 20-30 resultados orgánicos de Google
- Identifica todas las posiciones del dominio objetivo
- Proporciona datos estructurados por posición

### 2. Datos Enriquecidos
Para cada posición encontrada:
- URL exacta
- Título de la página
- Meta descripción
- Estimación de CTR (Click-Through Rate)
- Nivel de autoridad
- Valor potencial del clic
- Recomendaciones de mejora

### 3. Inteligencia de Tráfico
- CTR estimado basado en datos públicos
- Cálculo de potencial de tráfico combinado
- Comparativa con posiciones top 10
- Análisis de viabilidad de mejora

### 4. Recomendaciones Inteligentes
- Basadas en posición actual
- Contextualizadas al potencial de tráfico
- Orientadas a acciones concretas
- Diferenciadas por nivel de autoridad

## 🚀 Flujo de Uso

```
Usuario pregunta
    ↓
Skill captura (keyword + dominio)
    ↓
Construye URL de búsqueda
    ↓
Solicita a firecrawl MCP scraping
    ↓
Procesa HTML de resultados
    ↓
Filtra por dominio objetivo
    ↓
Calcula métricas y CTR
    ↓
Genera reporte estruturado
    ↓
Usuario recibe análisis completo
```

## 💡 Casos de Uso Reales

### Uso 1: Monitoreo de Rankings
**Scenario**: Necesitas verificar posiciones actuales
```
Input: "¿Dónde aparece example.com para 'marketing digital'?"
Output: Listado de posiciones con datos completos
```

### Uso 2: Análisis Competitivo
**Scenario**: Quieres entender competencia
```
Input: "Analiza 'agencia marketing madrid' y dónde está miecommerce.es"
Output: Posición del dominio + contexto de competidores top 3
```

### Uso 3: Validación de Contenido
**Scenario**: Has publicado contenido nuevo
```
Input: "Publiqué sobre 'SEO técnico'. ¿Dónde aparece ahora?"
Output: Posición del nuevo contenido + potencial de mejora
```

### Uso 4: Due Diligence
**Scenario**: Vas a invertir/comprar una web
```
Input: "¿Cuál es el perfil de visibilidad de este dominio?"
Output: Mapa completo de posiciones principales
```

## 📊 Ejemplo de Salida

### Entrada
```
"Analiza dónde aparece example.com en 'SEO Barcelona'"
```

### Salida
```
ANÁLISIS SERP: SEO Barcelona
Dominio: example.com
Fecha: 2026-05-06

📍 POSICIÓN 1
├─ URL: https://example.com/seo-barcelona
├─ Título: "SEO Barcelona - Posicionamiento Web"
├─ CTR estimado: 35% de clics
├─ Autoridad: Very High
└─ Acción: Mantener y mejorar E-E-A-T

📍 POSICIÓN 15
├─ URL: https://example.com/blog/
├─ Título: "Blog de SEO"
├─ CTR estimado: 2% de clics
├─ Autoridad: Medium
└─ Acción: Optimizar title/description

RESUMEN:
- Total posiciones: 2
- Mejor posición: 1
- CTR combinado: ~37%
- Recomendación: Excelente cobertura ✓
```

## 🔧 Especificaciones Técnicas

### Herramientas Utilizadas
- **Firecrawl MCP**: Para scraping de SERPs
- **Python 3.8+**: Lenguaje principal
- **BeautifulSoup**: Para parsing HTML (opcional)
- **urllib**: Para construcción de URLs

### Límites y Restricciones
- Máximo: 20 búsquedas/hora por IP
- Espera: 3 segundos mínimo entre búsquedas
- Resultados: Top 30 de Google
- Timeout: 30 segundos

### Selectores Google (Actualizados)
- Contenedor: `.MjjYud`, `.g`
- Título: `h3.LC20lb`
- URL: `.tjvcx`, `cite`
- Descripción: `.VwiC3b`, `.s`

## 📈 Estimaciones de CTR

Basadas en estudios públicos de comportamiento de usuarios:

| Posición | CTR Range | Valor |
|----------|-----------|-------|
| 1 | 28-42% | ⭐⭐⭐⭐⭐ |
| 2 | 14-22% | ⭐⭐⭐⭐ |
| 3 | 9-15% | ⭐⭐⭐⭐ |
| 4-10 | 2-8% | ⭐⭐⭐ |
| 11-20 | 0.5-2% | ⭐⭐ |
| 21-30 | <0.5% | ⭐ |

## ⚠️ Limitaciones

1. **Resultados personalizados**: Google personaliza por ubicación/historial
2. **Cambios constantes**: A/B testing continuo de Google
3. **No hay histórico**: Snapshot del momento, no serie temporal
4. **Datos estimados**: CTR son promedios, no reales
5. **Rate limiting**: Google limita búsquedas desde IP

## 🎓 Documentación Disponible

| Archivo | Contenido |
|---------|----------|
| `SKILL.md` | Especificación completa de la skill |
| `README.md` | Guía general de uso |
| `references/usage_guide.md` | Ejemplos y mejores prácticas |
| `references/firecrawl_integration.md` | Detalles técnicos de integración |
| `scripts/analyze_serp.py` | Código ejecutable |
| `test_cases.json` | Casos de prueba |

## 🔗 Integraciones Futuras

- Google Search Console API
- Google Analytics 4 API
- Ahrefs API (rankings históricos)
- SEMrush API (análisis competitivo)
- Slack/Discord (notificaciones)
- Google Sheets (automatización)

## 🎯 KPIs de Éxito

✅ Exactitud de posiciones: >95%
✅ Tiempo de respuesta: <5 segundos
✅ Tasa de error: <5%
✅ Cobertura de datos: >90% campos solicitados
✅ Recomendaciones útiles: >80% de utilidad

## 🚦 Estado de Desarrollo

### Versión 1.0 - Funcionalidad Base ✅
- [x] Análisis SERP básico
- [x] Cálculo de CTR estimado
- [x] Generación de reporte
- [x] Recomendaciones inteligentes

### Versión 1.1 - En Desarrollo (Planificado)
- [ ] Filtros avanzados por tipo de resultado
- [ ] Análisis de featured snippets
- [ ] Comparativa multi-dominio
- [ ] Exportación a formatos múltiples

### Versión 2.0 - Futura
- [ ] Histórico de posiciones
- [ ] Análisis multi-país
- [ ] Integración GSC
- [ ] Alertas automáticas

## 💬 Preguntas Frecuentes

**P: ¿Afecta el análisis a mi ranking?**
R: No, es solo lectura. Google no lo ve como infracción.

**P: ¿Qué tan exactos son los CTR?**
R: Son rangos promedios. Depende de meta description y brand.

**P: ¿Por qué no aparece mi dominio?**
R: Posiblemente está en posición >30 o no es relevante para esa palabra clave.

**P: ¿Puedo comparar con competidores?**
R: Sí, analiza el mismo SERP para cada dominio y compara.

**P: ¿Se actualiza en tiempo real?**
R: Es un snapshot del momento. Los SERPs cambian constantemente.

## 📞 Soporte y Contacto

- **Issues**: Crear issue en repositorio
- **Documentación**: Leer referencias/ completas
- **Mejoras**: Sugerir en GitHub Discussions
- **Bugs**: Reportar con detalles en Issues

---

**Última actualización**: Mayo 2026
**Mantenedor**: Tu nombre / Equipo
**Versión actual**: 1.0.0
