# Guía de Contribución

¡Gracias por tu interés en contribuir a **SERP Analyzer**! Esta guía te ayudará a contribuir de forma efectiva.

## 📋 Código de Conducta

- Sé respetuoso y constructivo
- Incluye contexto en los issues
- Valida tus cambios antes de hacer PR

## 🐛 Reportar Bugs

1. Verifica que el bug no esté ya reportado
2. Crea un issue con:
   - **Título claro**: "Bug: [descripción]"
   - **Descripción**: Qué pasa y qué esperabas
   - **Reproducción**: Pasos para reproducirlo
   - **Entorno**: Python version, OS, etc.

**Ejemplo:**
```
Título: Bug: CTR estimado incorrecto para posición 0

Descripción:
El featured snippet (posición 0) calcula CTR incorrectamente.

Reproducción:
1. Analizar SERP con featured snippet
2. Observar CTR estimado

Esperado: CTR especial para posición 0
Actual: CTR de posición 1
```

## 💡 Sugerir Mejoras

1. Verifica que la mejora no esté ya sugerida
2. Crea un issue con:
   - **Título claro**: "Feature: [descripción]"
   - **Caso de uso**: Por qué necesitas esto
   - **Beneficio**: Cómo ayuda a usuarios

## 🔧 Pull Requests

### Antes de hacer PR:
1. Fork el repositorio
2. Crea rama: `git checkout -b feature/tu-feature`
3. Haz cambios pequeños y enfocados
4. Escribe tests si aplica
5. Actualiza documentación

### Al hacer PR:
1. Describe qué cambias y por qué
2. Referencia el issue relacionado: "Fixes #123"
3. Asegura que el código pasa tests
4. Actualiza CHANGELOG.md

**Template PR:**
```markdown
## Descripción
Breve descripción de los cambios

## Tipo de cambio
- [ ] Bug fix
- [ ] Feature nueva
- [ ] Mejora documentación
- [ ] Refactoring

## Cómo se testó
Describe cómo verificaste que funciona

## Checklist
- [ ] Mi código sigue el estilo del proyecto
- [ ] Actualicé la documentación
- [ ] Agregué tests
- [ ] Los tests pasan localmente
```

## 📝 Estilo de Código

### Python
```python
# Variables en snake_case
my_variable = "value"

# Funciones descriptivas
def calculate_ctr_estimate(position: int) -> Tuple[float, float]:
    """Calcular rango de CTR estimado para una posición."""
    ...

# Type hints
def analyze_serp(query: str, domain: str) -> Dict[str, Any]:
    ...

# Docstrings en formato Google
def example_function(param1: str, param2: int) -> bool:
    """
    Una línea resumen.
    
    Párrafo más largo explicando la función.
    
    Args:
        param1: Descripción del parámetro 1
        param2: Descripción del parámetro 2
    
    Returns:
        Descripción del valor de retorno
        
    Raises:
        ValueError: Cuándo se lanza esta excepción
    """
    pass
```

### Markdown
```markdown
# Título H1
## Título H2

**Bold** para énfasis
`code` para código inline
[Link text](url) para links

# Listas
- Item 1
- Item 2
  - Sub-item
```

## 🧪 Testing

### Ejecutar tests:
```bash
python -m pytest tests/ -v
```

### Escribir tests:
```python
def test_normalize_domain():
    """Verificar que dominio se normaliza correctamente."""
    assert normalize_domain("www.example.com") == "example.com"
    assert normalize_domain("EXAMPLE.COM") == "example.com"
```

## 📚 Actualizar Documentación

1. Cambios en código → Actualiza docstring
2. Nuevas features → Actualiza README.md
3. Cambios en API → Actualiza SKILL.md
4. Ejemplos nuevos → Añade a usage_guide.md

## 🔄 Proceso de Review

1. Tu PR se revisa en 48 horas máximo
2. Se pueden pedir cambios
3. Una vez aprobado, se mergea automáticamente
4. El cambio aparece en la siguiente release

## 📦 Release Process

Las releases siguen [Semantic Versioning](https://semver.org/):
- MAJOR: cambios incompatibles (1.0 → 2.0)
- MINOR: nuevas features compatibles (1.0 → 1.1)
- PATCH: bug fixes (1.0 → 1.0.1)

## 🎯 Áreas donde podemos ayuda

- 🐛 Fixing bugs reportados
- 📝 Mejorar documentación
- 🧪 Añadir más tests
- 🌍 Traducir documentación
- ✨ Nuevas features (discute primero)
- 🎨 Mejorar ejemplos

## 💬 Comunidad

- **Issues**: Para reportar bugs y sugerir features
- **Discussions**: Para preguntas y debates
- **Pull Requests**: Para contribuciones de código

## ❓ Preguntas

Si tienes preguntas:
1. Revisa la documentación existente
2. Busca en issues cerrados
3. Abre una discussion
4. Contacta al mantenedor

---

**¡Gracias por contribuir!** 🎉

Cada aporte, sin importar el tamaño, ayuda a que SERP Analyzer sea mejor para todos.
