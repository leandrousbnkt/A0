"""
Aplicação Principal - Sistema Completo de Análise V3.0
"""

import os
import sys
import logging
from flask import Flask, jsonify
from flask_cors import CORS

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('system.log')
    ]
)

logger = logging.getLogger(__name__)

# Adicionar paths
sys.path.append(os.path.join(os.path.dirname(__file__), 'src', 'services'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'src', 'routes'))

def create_app():
    """Cria e configura a aplicação Flask"""
    
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'sistema-completo-analise-v3'
    app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max
    
    # Configurar CORS
    CORS(app, resources={
        r"/*": {
            "origins": "*",
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    # Registrar blueprints
    try:
        from complete_system_execution import complete_system_bp
        app.register_blueprint(complete_system_bp)
        logger.info("✅ Blueprint do sistema completo registrado")
    except ImportError as e:
        logger.error(f"❌ Erro ao importar blueprint: {e}")
    
    # Rota de saúde
    @app.route('/health', methods=['GET'])
    def health_check():
        """Verifica saúde da aplicação"""
        return jsonify({
            'status': 'healthy',
            'message': 'Sistema Completo de Análise V3.0',
            'timestamp': '2024-01-01T00:00:00Z',
            'version': '3.0.0'
        })
    
    # Rota principal
    @app.route('/', methods=['GET'])
    def index():
        """Página inicial"""
        return jsonify({
            'message': 'Sistema Completo de Análise V3.0',
            'description': 'Sistema avançado de análise de redes sociais com IA',
            'features': [
                'Busca massiva de redes sociais',
                'IA expert com 5 minutos de estudo',
                '4 avatares únicos com nomes reais',
                '19 drivers mentais customizados',
                'CPLs devastadores (5 fases)',
                'Análise preditiva robusta',
                'Relatório HTML (25+ páginas)'
            ],
            'endpoints': {
                'interface': '/interface',
                'execute': '/execute-complete-system',
                'health': '/system-health',
                'status': '/execution-status'
            }
        })
    
    # Handler de erros
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'success': False,
            'error': 'Endpoint não encontrado',
            'message': 'Verifique a URL e tente novamente'
        }), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        logger.error(f"Erro interno: {error}")
        return jsonify({
            'success': False,
            'error': 'Erro interno do servidor',
            'message': 'Tente novamente em alguns instantes'
        }), 500
    
    return app

def main():
    """Função principal"""
    try:
        logger.info("🚀 Iniciando Sistema Completo de Análise V3.0")
        
        # Criar diretórios necessários
        os.makedirs('analyses_data', exist_ok=True)
        os.makedirs('viral_images', exist_ok=True)
        os.makedirs('relatorios_intermediarios', exist_ok=True)
        
        # Criar aplicação
        app = create_app()
        
        # Verificar se PyMuPDF está instalado
        try:
            import fitz
            logger.info("✅ PyMuPDF disponível")
        except ImportError:
            logger.warning("⚠️ PyMuPDF não encontrado - instalando...")
            os.system("pip install PyMuPDF")
        
        # Verificar outras dependências
        required_packages = [
            'flask', 'flask-cors', 'requests', 'beautifulsoup4', 
            'pandas', 'numpy', 'scikit-learn', 'nltk', 'textblob'
        ]
        
        missing_packages = []
        for package in required_packages:
            try:
                __import__(package.replace('-', '_'))
            except ImportError:
                missing_packages.append(package)
        
        if missing_packages:
            logger.warning(f"⚠️ Pacotes ausentes: {missing_packages}")
            logger.info("📦 Instalando dependências...")
            for package in missing_packages:
                os.system(f"pip install {package}")
        
        logger.info("✅ Sistema pronto para execução")
        logger.info("🌐 Acesse: http://localhost:12000/interface")
        
        # Executar aplicação
        app.run(
            host='0.0.0.0',
            port=12000,
            debug=False,
            threaded=True
        )
        
    except Exception as e:
        logger.error(f"❌ Erro crítico na inicialização: {e}")
        raise

if __name__ == '__main__':
    main()