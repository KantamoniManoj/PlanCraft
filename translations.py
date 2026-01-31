"""
Multi-language translations
Supports: English, Hindi, Telugu
"""

TRANSLATIONS = {
    'en': {
        # Navigation & Header
        'app_title': 'AI-Powered Construction Planning',
        'app_subtitle': 'Transform your construction vision into reality with intelligent project estimation, automated scheduling, and professional blueprints',
        'language': 'Language',
        'theme': 'Theme',
        'light': 'Light',
        'dark': 'Dark',
        
        # Features
        'feature_privacy': 'Privacy-First Local AI',
        'feature_instant': 'Instant Calculations',
        'feature_blueprints': 'Professional Blueprints',
        'feature_costing': 'Accurate Costing',
        
        # Form Labels
        'project_details': 'Project Details',
        'built_up_area': 'Built-up Area (sq. yards)',
        'built_up_area_placeholder': 'e.g., 1500',
        'building_type': 'Building Type',
        'num_floors': 'Number of Floors',
        'timeline_days': 'Project Timeline (days)',
        'timeline_placeholder': 'e.g., 120',
        'generate_plan': 'Generate Project Plan',
        
        # Results
        'cost_summary': 'Cost Summary',
        'total_cost': 'Total Project Cost',
        'material_cost': 'Material Cost',
        'labor_cost': 'Labor Cost',
        'cost_per_sqyd': 'Cost per Sq. Yard',
        'materials_required': 'Materials Required',
        'labor_requirements': 'Labor Requirements',
        'project_timeline': 'Project Timeline',
        'professional_blueprint': 'Professional Blueprint',
        'ai_schedule': 'AI-Generated Weekly Schedule',
        
        # Materials
        'cement': 'Cement',
        'steel': 'Steel',
        'sand': 'Sand',
        'aggregate': 'Aggregate',
        
        # Labor
        'total_person_days': 'Total Person-Days',
        'average_workers': 'Average Workers',
        'skilled': 'Skilled',
        'semi_skilled': 'Semi-Skilled',
        'unskilled': 'Unskilled',
        
        # What-If Analysis
        'what_if_analysis': 'What-If Analysis',
        'adjust_timeline': 'Adjust Timeline',
        'adjust_costs': 'Adjust Material Costs',
        'days': 'days',
        'recalculate': 'Recalculate',
        'timeline_change': 'Timeline Change',
        'cost_change': 'Cost Change',
        
        # Charts
        'cost_breakdown': 'Cost Breakdown',
        'cost_comparison': 'Cost Comparison',
        'materials': 'Materials',
        'labor': 'Labor',
        'equipment': 'Equipment',
        'overhead': 'Overhead',
        
        # Controls
        'zoom_in': 'Zoom In',
        'zoom_out': 'Zoom Out',
        'reset_zoom': 'Reset Zoom',
        'download': 'Download',
        
        # Status
        'ai_ready': 'AI Model Ready',
        'ai_offline': 'AI Offline - Calculations only mode',
        'loading': 'Generating your project plan...',
        
        # Footer
        'powered_by': 'Powered by IBM Granite 3.3 2B via Ollama',
        'privacy_first': 'Privacy-First Local AI',
        'built_with': 'Built with Flask, Python, and Modern Web Technologies'
    },
    
    'hi': {
        # Navigation & Header
        'app_title': 'AI-संचालित निर्माण योजना',
        'app_subtitle': 'बुद्धिमान परियोजना अनुमान, स्वचालित शेड्यूलिंग और पेशेवर ब्लूप्रिंट के साथ अपने निर्माण दृष्टिकोण को वास्तविकता में बदलें',
        'language': 'भाषा',
        'theme': 'थीम',
        'light': 'लाइट',
        'dark': 'डार्क',
        
        # Features
        'feature_privacy': 'गोपनीयता-प्रथम स्थानीय AI',
        'feature_instant': 'तुरंत गणना',
        'feature_blueprints': 'पेशेवर ब्लूप्रिंट',
        'feature_costing': 'सटीक लागत',
        
        # Form Labels
        'project_details': 'परियोजना विवरण',
        'built_up_area': 'निर्मित क्षेत्र (वर्ग गज)',
        'built_up_area_placeholder': 'उदा., 1500',
        'building_type': 'भवन प्रकार',
        'num_floors': 'मंजिलों की संख्या',
        'timeline_days': 'परियोजना समयरेखा (दिन)',
        'timeline_placeholder': 'उदा., 120',
        'generate_plan': 'परियोजना योजना बनाएं',
        
        # Results
        'cost_summary': 'लागत सारांश',
        'total_cost': 'कुल परियोजना लागत',
        'material_cost': 'सामग्री लागत',
        'labor_cost': 'श्रम लागत',
        'cost_per_sqyd': 'प्रति वर्ग गज लागत',
        'materials_required': 'आवश्यक सामग्री',
        'labor_requirements': 'श्रम आवश्यकताएं',
        'project_timeline': 'परियोजना समयरेखा',
        'professional_blueprint': 'पेशेवर ब्लूप्रिंट',
        'ai_schedule': 'AI-जनित साप्ताहिक कार्यक्रम',
        
        # Materials
        'cement': 'सीमेंट',
        'steel': 'स्टील',
        'sand': 'रेत',
        'aggregate': 'कुल',
        
        # Labor
        'total_person_days': 'कुल व्यक्ति-दिन',
        'average_workers': 'औसत कार्यकर्ता',
        'skilled': 'कुशल',
        'semi_skilled': 'अर्ध-कुशल',
        'unskilled': 'अकुशल',
        
        # What-If Analysis
        'what_if_analysis': 'क्या-अगर विश्लेषण',
        'adjust_timeline': 'समयरेखा समायोजित करें',
        'adjust_costs': 'सामग्री लागत समायोजित करें',
        'days': 'दिन',
        'recalculate': 'पुनर्गणना करें',
        'timeline_change': 'समयरेखा परिवर्तन',
        'cost_change': 'लागत परिवर्तन',
        
        # Charts
        'cost_breakdown': 'लागत विश्लेषण',
        'cost_comparison': 'लागत तुलना',
        'materials': 'सामग्री',
        'labor': 'श्रम',
        'equipment': 'उपकरण',
        'overhead': 'अधिव्यय',
        
        # Controls
        'zoom_in': 'ज़ूम इन',
        'zoom_out': 'ज़ूम आउट',
        'reset_zoom': 'ज़ूम रीसेट',
        'download': 'डाउनलोड',
        
        # Status
        'ai_ready': 'AI मॉडल तैयार',
        'ai_offline': 'AI ऑफ़लाइन - केवल गणना मोड',
        'loading': 'आपकी परियोजना योजना बनाई जा रही है...',
        
        # Footer
        'powered_by': 'Ollama के माध्यम से IBM Granite 3.3 2B द्वारा संचालित',
        'privacy_first': 'गोपनीयता-प्रथम स्थानीय AI',
        'built_with': 'Flask, Python और आधुनिक वेब प्रौद्योगिकियों के साथ निर्मित'
    },
    
    'te': {
        # Navigation & Header
        'app_title': 'AI-ఆధారిత నిర్మాణ ప్రణాళిక',
        'app_subtitle': 'తెలివైన ప్రాజెక్ట్ అంచనా, స్వయంచాలక షెడ్యూలింగ్ మరియు వృత్తిపరమైన బ్లూప్రింట్‌లతో మీ నిర్మాణ దృష్టిని వాస్తవంగా మార్చండి',
        'language': 'భాష',
        'theme': 'థీమ్',
        'light': 'లైట్',
        'dark': 'డార్క్',
        
        # Features
        'feature_privacy': 'గోప్యత-మొదటి స్థానిక AI',
        'feature_instant': 'తక్షణ లెక్కలు',
        'feature_blueprints': 'వృత్తిపరమైన బ్లూప్రింట్‌లు',
        'feature_costing': 'ఖచ్చితమైన ధర',
        
        # Form Labels
        'project_details': 'ప్రాజెక్ట్ వివరాలు',
        'built_up_area': 'నిర్మిత విస్తీర్ణం (చదరపు గజాలు)',
        'built_up_area_placeholder': 'ఉదా., 1500',
        'building_type': 'భవన రకం',
        'num_floors': 'అంతస్తుల సంఖ్య',
        'timeline_days': 'ప్రాజెక్ట్ కాలక్రమం (రోజులు)',
        'timeline_placeholder': 'ఉదా., 120',
        'generate_plan': 'ప్రాజెక్ట్ ప్రణాళికను రూపొందించండి',
        
        # Results
        'cost_summary': 'ఖర్చు సారాంశం',
        'total_cost': 'మొత్తం ప్రాజెక్ట్ ఖర్చు',
        'material_cost': 'మెటీరియల్ ఖర్చు',
        'labor_cost': 'కార్మిక ఖర్చు',
        'cost_per_sqyd': 'చదరపు గజకు ఖర్చు',
        'materials_required': 'అవసరమైన మెటీరియల్స్',
        'labor_requirements': 'కార్మిక అవసరాలు',
        'project_timeline': 'ప్రాజెక్ట్ కాలక్రమం',
        'professional_blueprint': 'వృత్తిపరమైన బ్లూప్రింట్',
        'ai_schedule': 'AI-రూపొందించిన వారపు షెడ్యూల్',
        
        # Materials
        'cement': 'సిమెంట్',
        'steel': 'ఉక్కు',
        'sand': 'ఇసుక',
        'aggregate': 'మొత్తం',
        
        # Labor
        'total_person_days': 'మొత్తం వ్యక్తి-రోజులు',
        'average_workers': 'సగటు కార్మికులు',
        'skilled': 'నైపుణ్యం కలిగిన',
        'semi_skilled': 'అర్ధ-నైపుణ్యం',
        'unskilled': 'నైపుణ్యం లేని',
        
        # What-If Analysis
        'what_if_analysis': 'ఏమైతే విశ్లేషణ',
        'adjust_timeline': 'కాలక్రమాన్ని సర్దుబాటు చేయండి',
        'adjust_costs': 'మెటీరియల్ ఖర్చులను సర్దుబాటు చేయండి',
        'days': 'రోజులు',
        'recalculate': 'మళ్లీ లెక్కించండి',
        'timeline_change': 'కాలక్రమ మార్పు',
        'cost_change': 'ఖర్చు మార్పు',
        
        # Charts
        'cost_breakdown': 'ఖర్చు వివరణ',
        'cost_comparison': 'ఖర్చు పోలిక',
        'materials': 'మెటీరియల్స్',
        'labor': 'కార్మికులు',
        'equipment': 'పరికరాలు',
        'overhead': 'అదనపు',
        
        # Controls
        'zoom_in': 'జూమ్ ఇన్',
        'zoom_out': 'జూమ్ అవుట్',
        'reset_zoom': 'జూమ్ రీసెట్',
        'download': 'డౌన్‌లోడ్',
        
        # Status
        'ai_ready': 'AI మోడల్ సిద్ధం',
        'ai_offline': 'AI ఆఫ్‌లైన్ - లెక్కలు మాత్రమే మోడ్',
        'loading': 'మీ ప్రాజెక్ట్ ప్రణాళికను రూపొందిస్తోంది...',
        
        # Footer
        'powered_by': 'Ollama ద్వారా IBM Granite 3.3 2B ద్వారా నడుస్తోంది',
        'privacy_first': 'గోప్యత-మొదటి స్థానిక AI',
        'built_with': 'Flask, Python మరియు ఆధునిక వెబ్ టెక్నాలజీలతో నిర్మించబడింది'
    }
}

def get_translation(language, key):
    """Get translation for a specific key"""
    return TRANSLATIONS.get(language, TRANSLATIONS['en']).get(key, key)

def get_all_translations(language):
    """Get all translations for a language"""
    return TRANSLATIONS.get(language, TRANSLATIONS['en'])
