import configparser

config = configparser.ConfigParser()
config.read('config.ini')  # Make sure this file is in the project root

# Extract PostgreSQL settings
db_config = {
    'host': config['postgresql']['host'],
    'database': config['postgresql']['database'],
    'user': config['postgresql']['user'],
    'password': config['postgresql']['password'],
    'port': config['postgresql']['port']
}



