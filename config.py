"""
Configuration settings for the Construction Planning System
"""

class Config:
    # Ollama Settings
    OLLAMA_HOST = "http://localhost:11434"
    OLLAMA_MODEL = "granite3.1-dense:2b"  # Default model name
    OLLAMA_TIMEOUT = 60  # seconds
    
    # Construction Constants (Default rates - can be customized)
    LABOR_COST_PER_DAY = 1000  # ₹ per person-day
    
    # Material costs (₹ per unit)
    CEMENT_COST_PER_BAG = 400  # 50kg bag
    STEEL_COST_PER_TON = 65000
    SAND_COST_PER_TON = 1500
    AGGREGATE_COST_PER_TON = 1800
    
    # Labor productivity (person-days per sq. yard)
    LABOR_PRODUCTIVITY = {
        'excavation': 0.05,
        'foundation': 0.15,
        'structure': 0.25,
        'masonry': 0.20,
        'finishing': 0.30,
        'plumbing_electrical': 0.15
    }
    
    # Material consumption rates (per sq. yard of built-up area)
    MATERIAL_RATES = {
        'cement_bags_per_sqyd': 0.4,  # 50kg bags
        'steel_tons_per_sqyd': 0.004,
        'sand_tons_per_sqyd': 0.05,
        'aggregate_tons_per_sqyd': 0.08
    }
    
    # Building configurations
    BUILDING_TYPES = {
        'G+0': {'floors': 1, 'height_factor': 1.0},
        'G+1': {'floors': 2, 'height_factor': 1.8},
        'G+2': {'floors': 3, 'height_factor': 2.6},
        'G+3': {'floors': 4, 'height_factor': 3.4},
        'G+4': {'floors': 5, 'height_factor': 4.2}
    }
    
    # Application settings
    SECRET_KEY = "construction-planning-secret-key-2024"
    DEBUG = True
    HOST = "0.0.0.0"
    PORT = 5000
