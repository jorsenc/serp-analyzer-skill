#!/usr/bin/env python3
"""
SERP Analyzer - Análisis de resultados de Google
Utiliza firecrawl para extraer posiciones de dominios en SERPs
"""

import json
import sys
import re
import urllib.parse
from datetime import datetime
from typing import List, Dict, Tuple, Optional

class SERPAnalyzer:
    """Analizador de resultados SERP"""
    
    # CTR estimado por posición (basado en datos públicos)
    CTR_BY_POSITION = {
        1: 0.35,
        2: 0.18,
        3: 0.12,
        4: 0.08,
        5: 0.06,
        6: 0.05,
        7: 0.04,
        8: 0.03,
        9: 0.03,
        10: 0.02,
    }
    
    def __init__(self, search_query: str, target_domain: str):
        """Inicializar analizador"""
        self.search_query = search_query
        self.target_domain = self.normalize_domain(target_domain)
        self.results = []
        self.found_positions = []
        
    @staticmethod
    def normalize_domain(domain: str) -> str:
        """Normalizar dominio para comparación"""
        # Remover protocolo
        domain = domain.replace("https://", "").replace("http://", "")
        # Remover www
        domain = domain.replace("www.", "")
        # Remover trailing slash
        domain = domain.rstrip("/")
        return domain.lower()
    
    @staticmethod
    def extract_domain_from_url(url: str) -> str:
        """Extraer dominio de una URL"""
        try:
            parsed = urllib.parse.urlparse(url)
            domain = parsed.netloc
            # Remover www
            domain = domain.replace("www.", "")
            return domain.lower()
        except:
            return ""
    
    def calculate_ctr_estimate(self, position: int) -> Tuple[float, float]:
        """Calcular rango de CTR estimado para una posición"""
        if position <= 10:
            ctr = self.CTR_BY_POSITION.get(position, 0.02)
            return (ctr * 0.8, ctr * 1.2)  # Rango ±20%
        elif position <= 20:
            return (0.01, 0.03)
        else:
            return (0.005, 0.01)
    
    def match_domain(self, result_url: str) -> bool:
        """Verificar si la URL pertenece al dominio objetivo"""
        result_domain = self.extract_domain_from_url(result_url)
        return self.target_domain in result_domain or result_domain == self.target_domain
    
    def parse_serp_results(self, raw_html: str) -> List[Dict]:
        """
        Parsear resultados SERP del HTML de Google
        
        Esta función espera que firecrawl haya proporcionado HTML limpio
        con estructura markdown o similar
        """
        results = []
        
        # Aquí iría la lógica de parsing del HTML
        # Por ahora, retornamos estructura esperada
        # En uso real, parseamos el HTML con BeautifulSoup o similar
        
        return results
    
    def analyze_from_firecrawl_data(self, serp_data: List[Dict]) -> List[Dict]:
        """
        Analizar datos SERP ya extraídos por firecrawl
        
        Esperamos que firecrawl nos devuelva algo como:
        [
            {
                "position": 1,
                "title": "...",
                "url": "...",
                "description": "...",
            },
            ...
        ]
        """
        self.results = serp_data
        self.found_positions = []
        
        for result in serp_data:
            position = result.get("position", 0)
            url = result.get("url", "")
            
            if self.match_domain(url):
                ctr_min, ctr_max = self.calculate_ctr_estimate(position)
                
                position_data = {
                    "position": position,
                    "url": url,
                    "domain": self.extract_domain_from_url(url),
                    "title": result.get("title", ""),
                    "description": result.get("description", ""),
                    "ctr_min_percent": round(ctr_min * 100, 1),
                    "ctr_max_percent": round(ctr_max * 100, 1),
                    "authority": self.estimate_authority(position),
                    "click_value": self.estimate_click_value(position),
                }
                
                self.found_positions.append(position_data)
        
        # Ordenar por posición
        self.found_positions.sort(key=lambda x: x["position"])
        
        return self.found_positions
    
    def estimate_authority(self, position: int) -> str:
        """Estimar autoridad relativa basada en posición"""
        if position <= 3:
            return "Very High"
        elif position <= 10:
            return "High"
        elif position <= 20:
            return "Medium"
        else:
            return "Low"
    
    def estimate_click_value(self, position: int) -> str:
        """Estimar valor de clic para esa posición"""
        if position <= 3:
            return "Critical - Top 3 visibility"
        elif position <= 10:
            return "High - First page visibility"
        elif position <= 20:
            return "Medium - Second page start"
        else:
            return "Low - Lower visibility"
    
    def generate_report(self) -> str:
        """Generar reporte formateado"""
        
        if not self.found_positions:
            return f"""
ANÁLISIS SERP: {self.search_query}
Dominio analizado: {self.target_domain}
Fecha del análisis: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

⚠️  NO SE ENCONTRARON POSICIONES

El dominio '{self.target_domain}' no apareció en los primeros 20-30 
resultados de Google para la búsqueda '{self.search_query}'.

Posibles razones:
- El dominio no está indexado para esta búsqueda
- La búsqueda es muy competitiva (dominio está en posiciones >30)
- Hay un error en el nombre del dominio
- Google personaliza los resultados de forma diferente
"""
        
        # Calcular estadísticas
        positions = [p["position"] for p in self.found_positions]
        best_position = min(positions)
        avg_position = sum(positions) / len(positions)
        total_ctr = sum((p["ctr_min_percent"] + p["ctr_max_percent"]) / 2 
                       for p in self.found_positions)
        
        report = f"""
{'='*70}
ANÁLISIS SERP: {self.search_query}
{'='*70}

Dominio analizado: {self.target_domain}
Fecha del análisis: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

RESULTADOS ENCONTRADOS
{'─'*70}
"""
        
        for pos_data in self.found_positions:
            report += f"""
📍 Posición {pos_data['position']}
   ├─ Dominio: {pos_data['domain']}
   ├─ URL: {pos_data['url']}
   ├─ Título: "{pos_data['title']}"
   ├─ Descripción: "{pos_data['description']}"
   ├─ CTR estimado: {pos_data['ctr_min_percent']:.1f}% - {pos_data['ctr_max_percent']:.1f}%
   ├─ Autoridad: {pos_data['authority']}
   └─ Valor de clic: {pos_data['click_value']}
"""
        
        report += f"""
{'─'*70}
RESUMEN ESTADÍSTICO
{'─'*70}

Total de posiciones encontradas: {len(self.found_positions)}
Mejor posición: {best_position}
Posición promedio: {avg_position:.1f}
CTR potencial combinado: {total_ctr:.1f}%

ANÁLISIS COMPETITIVO
{'─'*70}

Presencia en primera página (1-10): {sum(1 for p in self.found_positions if p['position'] <= 10)}
Presencia en segunda página (11-20): {sum(1 for p in self.found_positions if 11 <= p['position'] <= 20)}
Presencia en tercera página (21-30): {sum(1 for p in self.found_positions if 21 <= p['position'] <= 30)}

RECOMENDACIONES
{'─'*70}

1. {self._get_recommendation_1(best_position)}
2. {self._get_recommendation_2(total_ctr)}
3. {self._get_recommendation_3(len(self.found_positions))}

{'='*70}
"""
        
        return report
    
    @staticmethod
    def _get_recommendation_1(best_position: int) -> str:
        if best_position <= 3:
            return "✓ Excelente posición. Enfocarse en mantener y mejorar la señal de E-E-A-T"
        elif best_position <= 10:
            return "→ Buena posición. Trabajar en mejorar hacia top 3 optimizando title/meta description"
        elif best_position <= 20:
            return "↑ Posición mejorable. Considerar análisis de gap de contenido vs competidores top 10"
        else:
            return "⚠️  Posición baja. Revisar intención de búsqueda y relevancia del contenido"
    
    @staticmethod
    def _get_recommendation_2(ctr: float) -> str:
        if ctr >= 8:
            return "✓ CTR potencial significativo. Enfocarse en conversiones y experiencia de usuario"
        elif ctr >= 3:
            return "→ CTR potencial moderado. Mejorar fragmentos de búsqueda (snippets)"
        else:
            return "↑ CTR bajo. Necesario mejorar visibilidad y posición"
    
    @staticmethod
    def _get_recommendation_3(num_positions: int) -> str:
        if num_positions >= 3:
            return "✓ Múltiples posiciones. Excelente cobertura de palabra clave"
        elif num_positions > 0:
            return "→ Una o dos posiciones. Oportunidad de expandir contenido relacionado"
        else:
            return "⚠️  Sin posiciones encontradas. Estrategia de contenido necesaria"


def main():
    """Función principal para testing"""
    
    # Ejemplo de uso
    example_data = [
        {
            "position": 1,
            "title": "SEO Barcelona - Posicionamiento Web",
            "url": "https://example.com/seo-barcelona",
            "description": "Servicio de SEO profesional en Barcelona. Aumenta tu visibilidad..."
        },
        {
            "position": 3,
            "title": "Agencia Digital Barcelona",
            "url": "https://example.com/agencia",
            "description": "Agencia especializada en marketing digital y SEO en Barcelona..."
        },
        {
            "position": 15,
            "title": "Blog: Guía SEO 2024",
            "url": "https://example.com/blog/guia-seo",
            "description": "Guía completa de posicionamiento en buscadores..."
        }
    ]
    
    analyzer = SERPAnalyzer(
        search_query="SEO Barcelona",
        target_domain="example.com"
    )
    
    analyzer.analyze_from_firecrawl_data(example_data)
    print(analyzer.generate_report())
    
    # Guardar como JSON si se necesita
    output = {
        "search_query": analyzer.search_query,
        "target_domain": analyzer.target_domain,
        "analyzed_at": datetime.now().isoformat(),
        "positions_found": analyzer.found_positions,
        "summary": {
            "total_positions": len(analyzer.found_positions),
            "best_position": min([p["position"] for p in analyzer.found_positions]) if analyzer.found_positions else None,
            "avg_position": sum([p["position"] for p in analyzer.found_positions]) / len(analyzer.found_positions) if analyzer.found_positions else None,
        }
    }
    
    print("\nJSON Output:")
    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
