# cosmic_creator_suite_888/api.py - FastAPI app for Cosmic Creator Suite 888
from fastapi import FastAPI, HTTPException
from cosmic_core_framework.universal_logger import CosmicLogger
from cosmic_core_framework.cosmic_event_bus import _global_bus
from cosmic_core_framework.data_models.user_schema import UserProfile

app = FastAPI(title='Cosmic Creator Suite 888 API')
logger = CosmicLogger('creator')

@app.get('/health')
def health():
    logger.info('Creator health check OK')
    return {'status':'ok','service':'creator'}

@app.post('/render')
def render_template(template_id: str, assets: list):
    logger.info(f'Render request for template {template_id} with {len(assets)} assets')
    # publish event for rendering started
    _global_bus.publish('render.started', {'template':template_id, 'assets':len(assets)})
    # simple placeholder response
    return {'status':'rendered','template':template_id,'assets_count':len(assets)}

@app.get('/user/{user_id}')
def get_user(user_id: str):
    # placeholder fetching
    u = UserProfile(id=user_id, display_name='Racksson', life_path=8)
    return u.dict()
