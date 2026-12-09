
from api import create_app


# Development configuration
dev_app = create_app('config.DevelopmentConfig')
print("Development:", dev_app.config['DEBUG']) #create_app function loads the config values by app.config.from_object(config_object)
print("Development DB:", dev_app.config['DATABASE_URL'])


# Testing configuration
test_app = create_app('config.TestConfig')
print("Testing:", test_app.config['TESTING'])
print("Testing DB:", test_app.config['DATABASE_URL'])


# Production configuration
prod_app = create_app('config.ProductionConfig')
print("Production:", prod_app.config['DEBUG'])
print("Production DB:", prod_app.config['DATABASE_URL'])
