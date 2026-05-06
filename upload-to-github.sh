#!/bin/bash

################################################################################
# SERP ANALYZER SKILL - Script Automático de Subida a GitHub
# 
# Este script configura todo automáticamente y sube la skill a GitHub
# Uso: bash upload-to-github.sh "tu-usuario-github"
################################################################################

set -e  # Salir si hay error

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Variables
GITHUB_USER="${1}"
REPO_NAME="serp-analyzer-skill"
REPO_URL="https://github.com/${GITHUB_USER}/${REPO_NAME}.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║    SERP ANALYZER SKILL - Script de Subida a GitHub        ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Validar que se proporcionó usuario
if [ -z "$GITHUB_USER" ]; then
    echo -e "${RED}❌ Error: Debes proporcionar tu usuario de GitHub${NC}"
    echo ""
    echo "Uso: bash upload-to-github.sh \"tu-usuario-github\""
    echo ""
    echo "Ejemplo:"
    echo "  bash upload-to-github.sh \"juan-perez\""
    exit 1
fi

echo -e "${YELLOW}📋 Información de Subida:${NC}"
echo "   Usuario GitHub: $GITHUB_USER"
echo "   Nombre repo: $REPO_NAME"
echo "   URL: $REPO_URL"
echo ""

# Paso 1: Verificar que estamos en la carpeta correcta
echo -e "${BLUE}1️⃣  Verificando estructura de carpeta...${NC}"
if [ ! -f "SKILL.md" ] || [ ! -f "README.md" ]; then
    echo -e "${RED}❌ Error: No estamos en la carpeta correcta${NC}"
    echo "   Debes estar en: /mnt/user-data/outputs/serp-analyzer-skill/"
    exit 1
fi
echo -e "${GREEN}✅ Estructura verificada${NC}"
echo ""

# Paso 2: Configurar Git
echo -e "${BLUE}2️⃣  Configurando Git...${NC}"

# Obtener nombre y email actual
GIT_USER=$(git config user.name 2>/dev/null || echo "SERP Analyzer")
GIT_EMAIL=$(git config user.email 2>/dev/null || echo "no-reply@github.com")

echo "   Usuario Git: $GIT_USER"
echo "   Email Git: $GIT_EMAIL"
echo -e "${GREEN}✅ Git configurado${NC}"
echo ""

# Paso 3: Inicializar repositorio si es necesario
echo -e "${BLUE}3️⃣  Inicializando repositorio local...${NC}"
if [ ! -d ".git" ]; then
    echo "   Creando nuevo repositorio..."
    git init
    echo -e "${GREEN}✅ Repositorio creado${NC}"
else
    echo "   Repositorio ya existe"
    echo -e "${GREEN}✅ Listo${NC}"
fi
echo ""

# Paso 4: Configurar remoto
echo -e "${BLUE}4️⃣  Configurando remoto de GitHub...${NC}"

# Eliminar remoto existente si lo hay
if git remote | grep -q "origin"; then
    echo "   Removiendo remoto existente..."
    git remote remove origin
fi

# Agregar nuevo remoto
git remote add origin "$REPO_URL"
echo "   Remote: $REPO_URL"
echo -e "${GREEN}✅ Remoto configurado${NC}"
echo ""

# Paso 5: Agregar archivos
echo -e "${BLUE}5️⃣  Agregando archivos al stage...${NC}"
git add .
echo -e "${GREEN}✅ Archivos agregados${NC}"
echo ""

# Paso 6: Verificar cambios
echo -e "${BLUE}6️⃣  Archivos a subir:${NC}"
git status --short | head -20
FILE_COUNT=$(git status --short | wc -l)
echo "   Total: $FILE_COUNT archivos"
echo ""

# Paso 7: Hacer commit
echo -e "${BLUE}7️⃣  Creando primer commit...${NC}"
git commit -m "feat: Initial release of SERP Analyzer skill v1.0.0

- Complete SERP analysis functionality
- Firecrawl MCP integration
- Comprehensive documentation (1500+ lines)
- Test cases and examples included
- Ready for production use

Features:
- Top 20-30 Google SERP analysis
- CTR estimation by position
- Authority level detection
- Actionable recommendations
- Multi-language support"

echo -e "${GREEN}✅ Commit creado${NC}"
echo ""

# Paso 8: Renombrar rama a main
echo -e "${BLUE}8️⃣  Preparando rama principal...${NC}"
CURRENT_BRANCH=$(git rev-parse --abbrev-ref HEAD)
if [ "$CURRENT_BRANCH" != "main" ]; then
    echo "   Renombrando rama de '$CURRENT_BRANCH' a 'main'..."
    git branch -M main
fi
echo -e "${GREEN}✅ Rama configurada${NC}"
echo ""

# Paso 9: Instruir al usuario
echo -e "${YELLOW}⚠️  PRÓXIMO PASO IMPORTANTE:${NC}"
echo ""
echo "Necesitas crear el repositorio en GitHub manualmente:"
echo ""
echo "1. Abre: https://github.com/new"
echo ""
echo "2. Rellena:"
echo "   - Repository name: $REPO_NAME"
echo "   - Description: Specialized Claude skill for analyzing Google SERPs"
echo "   - Visibility: Public"
echo "   - License: MIT"
echo ""
echo "3. Click en 'Create repository'"
echo ""
echo "4. Luego ejecuta este comando:"
echo ""
echo -e "${GREEN}git push -u origin main${NC}"
echo ""
echo "Después de ejecutar el push, tu skill estará en GitHub!"
echo ""

# Paso 10: Pregunta si crear el repo automáticamente
echo -e "${BLUE}9️⃣  ¿Tienes ya el repositorio creado en GitHub?${NC}"
echo ""
echo "Opciones:"
echo "  1) Sí, ya está creado (ejecutar push ahora)"
echo "  2) No, lo crearé manual después"
echo "  3) Cancelar"
echo ""
read -p "Selecciona opción (1-3): " option

case $option in
    1)
        echo ""
        echo -e "${BLUE}Ejecutando push a GitHub...${NC}"
        echo ""
        if git push -u origin main; then
            echo ""
            echo -e "${GREEN}╔════════════════════════════════════════════════════════════╗${NC}"
            echo -e "${GREEN}║          ✅ ¡ÉXITO! Skill subida a GitHub                 ║${NC}"
            echo -e "${GREEN}╚════════════════════════════════════════════════════════════╝${NC}"
            echo ""
            echo "Tu skill está disponible en:"
            echo -e "${GREEN}$REPO_URL${NC}"
            echo ""
            echo "Próximos pasos:"
            echo "1. Abre https://github.com/$GITHUB_USER/$REPO_NAME"
            echo "2. Agrega topics: claude-skill, seo, google-search, python"
            echo "3. Habilita Discussions en Settings"
            echo ""
        else
            echo -e "${RED}❌ Error al hacer push${NC}"
            echo ""
            echo "Posibles causas:"
            echo "- No hay internet"
            echo "- Credenciales incorrectas"
            echo "- El repositorio no existe en GitHub"
            echo ""
            echo "Intenta ejecutar manualmente:"
            echo "  git push -u origin main"
            exit 1
        fi
        ;;
    2)
        echo ""
        echo -e "${YELLOW}⏸️  Esperando que crees el repositorio...${NC}"
        echo ""
        echo "Pasos:"
        echo "1. Abre: https://github.com/new"
        echo "2. Name: $REPO_NAME"
        echo "3. Description: Specialized Claude skill for analyzing Google SERPs"
        echo "4. Public + MIT License"
        echo "5. Click 'Create repository'"
        echo ""
        echo "Cuando esté listo, ejecuta:"
        echo -e "${GREEN}git push -u origin main${NC}"
        echo ""
        ;;
    3)
        echo ""
        echo -e "${YELLOW}Cancelado. Para subir después, ejecuta:${NC}"
        echo -e "${GREEN}git push -u origin main${NC}"
        echo ""
        ;;
    *)
        echo -e "${RED}Opción inválida${NC}"
        exit 1
        ;;
esac

echo -e "${BLUE}════════════════════════════════════════════════════════════${NC}"
echo -e "${BLUE}Script completado ✅${NC}"
echo -e "${BLUE}════════════════════════════════════════════════════════════${NC}"
