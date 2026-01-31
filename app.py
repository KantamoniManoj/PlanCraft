"""
AI-Powered Construction Project Planning System
Flask application with Ollama integration
"""
from flask import Flask, render_template, request, jsonify
import traceback

from config import Config
from calculations.construction_engine import ConstructionEngine
from visualization.blueprint_generator import BlueprintGenerator
from ai.ollama_client import OllamaClient
from ai.prompt_templates import get_schedule_prompt, get_blueprint_prompt
from ai.response_parser import parse_schedule_response

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize Ollama client
ollama = OllamaClient()


@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')


@app.route('/api/ollama-status')
def ollama_status():
    """Check if Ollama server is available"""
    available = ollama.is_available()
    return jsonify({
        'available': available,
        'model': Config.OLLAMA_MODEL if available else None
    })


@app.route('/api/translations/<language>')
def get_translations(language):
    """Get translations for specified language"""
    from translations import get_all_translations
    translations = get_all_translations(language)
    return jsonify(translations)


@app.route('/debug')
def debug_page():
    """Debug page for testing"""
    return render_template('debug.html')



@app.route('/api/generate-plan', methods=['POST'])
def generate_plan():
    """
    Generate complete construction project plan
    
    Expected JSON input:
    {
        "built_up_area": float,
        "floors": int,
        "timeline_days": int,
        "building_type": str
    }
    
    Returns:
        JSON with complete project analysis
    """
    try:
        # Parse request data
        data = request.get_json()
        
        built_up_area = data.get('built_up_area')
        floors = data.get('floors')
        timeline_days = data.get('timeline_days')
        building_type = data.get('building_type', 'G+2')
        
        # Validation
        if not all([built_up_area, floors, timeline_days]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        if built_up_area <= 0 or floors <= 0 or timeline_days < 30:
            return jsonify({'error': 'Invalid input values'}), 400
        
        # Initialize calculation engine
        engine = ConstructionEngine(
            built_up_area=float(built_up_area),
            floors=int(floors),
            timeline_days=int(timeline_days),
            building_type=building_type
        )
        
        # Generate complete estimate
        estimate = engine.generate_complete_estimate()
        
        # Generate blueprint
        room_config = estimate['room_configuration']
        blueprint_gen = BlueprintGenerator(
            built_up_area=float(built_up_area),
            room_config=room_config
        )
        
        blueprint_svg = blueprint_gen.generate_svg()
        room_list = blueprint_gen.get_room_list()
        
        # Prepare response data
        response_data = {
            'project_info': estimate['project_info'],
            'cost_breakdown': estimate['cost_breakdown'],
            'labor_requirements': estimate['labor_requirements'],
            'phase_timeline': estimate['phase_timeline'],
            'room_configuration': room_config,
            'room_list': room_list,
            'blueprint_svg': blueprint_svg
        }
        
        # Try to generate AI insights (non-blocking)
        try:
            if ollama.is_available():
                # Generate AI schedule
                schedule_prompt = get_schedule_prompt({
                    'built_up_area': built_up_area,
                    'floors': floors,
                    'timeline_days': timeline_days,
                    'building_type': building_type,
                    'phases': estimate['phase_timeline']
                })
                
                ai_response = ollama.generate(schedule_prompt)
                
                if not ai_response.startswith('Error'):
                    parsed_schedule = parse_schedule_response(ai_response)
                    response_data['ai_schedule'] = parsed_schedule
                    response_data['ai_schedule_raw'] = ai_response
                else:
                    response_data['ai_schedule'] = None
                    response_data['ai_note'] = 'AI scheduling unavailable'
            else:
                response_data['ai_schedule'] = None
                response_data['ai_note'] = 'Ollama server not available'
        except Exception as ai_error:
            print(f"AI generation error (non-critical): {ai_error}")
            response_data['ai_schedule'] = None
            response_data['ai_note'] = 'AI features temporarily unavailable'
        
        return jsonify(response_data)
        
    except Exception as e:
        print(f"Error generating plan: {e}")
        print(traceback.format_exc())
        return jsonify({
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 500


@app.route('/api/optimize-timeline', methods=['POST'])
def optimize_timeline():
    """Optimize project timeline with AI suggestions"""
    try:
        data = request.get_json()
        
        # Generate optimization prompt
        if not ollama.is_available():
            return jsonify({'error': 'AI service unavailable'}), 503
        
        from ai.prompt_templates import get_optimization_prompt
        prompt = get_optimization_prompt(data)
        
        response = ollama.generate(prompt)
        
        return jsonify({
            'recommendations': response
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/analyze-risks', methods=['POST'])
def analyze_risks():
    """Analyze project risks using AI"""
    try:
        data = request.get_json()
        
        if not ollama.is_available():
            return jsonify({'error': 'AI service unavailable'}), 503
        
        from ai.prompt_templates import get_risk_analysis_prompt
        prompt = get_risk_analysis_prompt(data)
        
        response = ollama.generate(prompt)
        
        return jsonify({
            'risk_analysis': response
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def server_error(e):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    print("=" * 70)
    print("🏗️  AI-Powered Construction Project Planning System")
    print("=" * 70)
    print(f"\n📍 Server: http://{Config.HOST}:{Config.PORT}")
    print(f"🤖 AI Model: {Config.OLLAMA_MODEL}")
    print(f"🔧 Ollama Host: {Config.OLLAMA_HOST}")
    
    # Check Ollama availability
    if ollama.is_available():
        print("✅ Ollama server is ONLINE - AI features enabled")
    else:
        print("⚠️  Ollama server is OFFLINE - Running in calculation-only mode")
    
    print("\n" + "=" * 70)
    print("Ready to plan your construction projects! 🚀")
    print("=" * 70 + "\n")
    
    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    )
