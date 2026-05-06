# Changelog

Todos los cambios notables en este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [1.0.0] - 2026-05-06

### Añadido
- Skill completa de análisis SERP
- Integración con Firecrawl MCP
- Análisis de top 20-30 resultados de Google
- Cálculo inteligente de CTR por posición
- Estimación de autoridad relativa
- Sistema de recomendaciones contextuales
- Soporte multi-idioma y país
- 8 casos de prueba completos
- Documentación exhaustiva (1500+ líneas)
- Ejemplos de uso (15+ prompts)
- Guía de troubleshooting
- Script Python ejecutable (400+ líneas)

### Características
- `SERPAnalyzer` clase principal
- Métodos para análisis de resultados
- Cálculo automático de CTR (CTR_BY_POSITION tabla)
- Normalización de dominios
- Extracción de dominio desde URL
- Generación de reportes en múltiples formatos
- Validación de datos SERP

### Documentación
- SKILL.md - Especificación técnica (500+ líneas)
- README.md - Guía de usuario
- usage_guide.md - Casos de uso y ejemplos
- firecrawl_integration.md - Detalles técnicos

### Testeo
- test_cases.json con 8 casos variados
- Script de demostración funcional
- Validación de estructura de datos

---

## [Unreleased]

### Planeado para v1.1
- [ ] Histórico de cambios de posición
- [ ] Análisis multi-país simultáneo
- [ ] Integración Google Search Console
- [ ] Featured snippet detection automático
- [ ] Análisis automático de gap de contenido

### Planeado para v1.2
- [ ] Integración Ahrefs API
- [ ] Integración SEMrush API
- [ ] Alertas de cambios significativos
- [ ] Exportación a Google Sheets
- [ ] Dashboard web

### Planeado para v2.0
- [ ] Histórico temporal completo
- [ ] Machine learning para prediciones
- [ ] Análisis de competidor N-way
- [ ] Mobile vs Desktop SERP analysis
- [ ] Rich snippet detection completo

---

## Convención de Commits

Usamos [Conventional Commits](https://www.conventionalcommits.org/):

```
<tipo>(<alcance>): <descripción>

<cuerpo>

<pie>
```

### Tipos:
- `feat`: Nueva feature
- `fix`: Bug fix
- `docs`: Cambios en documentación
- `style`: Formato, missing semicolons, etc
- `refactor`: Refactoring de código
- `perf`: Mejoras de performance
- `test`: Añadir tests

### Ejemplo:
```
feat(analyzer): Add CTR calculation for position 0

Implement special CTR handling for featured snippets.
CTR for position 0 now properly calculates based on
snippet type and content.

Fixes #42
```

---

## Versionado

### Versión Actual: 1.0.0

La versión sigue [Semantic Versioning](https://semver.org/lang/es/):

- **MAJOR**: Cambios incompatibles con versiones anteriores
- **MINOR**: Nuevas funcionalidades compatibles hacia atrás
- **PATCH**: Bug fixes compatibles hacia atrás

---

## Cómo Reportar un Cambio

1. Los cambios significativos deben tener una línea "BREAKING CHANGE:" en el pie
2. Las nuevas features se documentan en sección "Añadido"
3. Los bugs arreglados se listan en "Arreglado"
4. Los cambios deprecados en "Deprecado"

---

## Próxima Release

**Estimada**: Q3 2026

**Cambios esperados:**
- Histórico de rankings
- Multi-idioma mejorado
- Optimizaciones de performance
- Más casos de uso documentados
