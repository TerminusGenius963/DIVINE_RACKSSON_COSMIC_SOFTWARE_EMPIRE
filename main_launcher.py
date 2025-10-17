"""main_launcher.py - API Gateway for Divine Racksson Empire"""
from fastapi import FastAPI
import uvicorn
from cosmic_core_framework.universal_logger import CosmicLogger
from cosmic_core_framework.cosmic_constants import COSMIC_WELCOME

logger = CosmicLogger()

app = FastAPI(title='Divine Racksson Cosmic Software Empire Gateway')

@app.get('/')
def read_root():
    logger.info('Gateway root hit')
    return {'message': COSMIC_WELCOME}

# Mount sub-apps (they import FastAPI apps defined in product packages)
try:
    from cosmic_creator_suite_888.api import app as creator_app
    app.mount('/creator', creator_app)
    logger.info('Mounted Cosmic Creator Suite at /creator')
except Exception as e:
    logger.error(f'Could not mount creator app: {e}')

try:
    from quantum_business_alchemist.api import app as business_app
    app.mount('/business', business_app)
    logger.info('Mounted Quantum Business Alchemist at /business')
except Exception as e:
    logger.error(f'Could not mount business app: {e}')

try:
    from rackxss_ryu_digital_dojo.api import app as dojo_app
    app.mount('/dojo', dojo_app)
    logger.info('Mounted Rackxss Ryu Digital Dojo at /dojo')
except Exception as e:
    logger.error(f'Could not mount dojo app: {e}')

def main():
    logger.info('Starting Gateway on 0.0.0.0:8000')
    uvicorn.run('main_launcher:app', host='0.0.0.0', port=8000, reload=False)

if __name__ == '__main__':
    main()
