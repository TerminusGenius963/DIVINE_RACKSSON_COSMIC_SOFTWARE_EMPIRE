# content_scheduler.py - schedule posts for platforms
def schedule_post(platform, payload, when):
    return {'platform':platform,'scheduled_for':when}
