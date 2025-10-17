from cosmic_core_framework.cosmic_constants import COSMIC_WELCOME
from cosmic_core_framework.universal_logger import CosmicLogger
def start_dashboard(user_id='racksson'):
    logger = CosmicLogger()
    logger.info('Starting Cosmic Creator Suite 888 dashboard for %s' % user_id)
    return COSMIC_WELCOME
