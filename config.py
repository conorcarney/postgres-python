import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class DatabaseConfig:
    """Database configuration class"""
    
    def __init__(self):
        self.host = os.getenv('DB_HOST')
        self.port = int(os.getenv('DB_PORT', 5432))
        self.database = os.getenv('DB_NAME')
        self.user = os.getenv('DB_USER')
        self.password = os.getenv('DB_PASSWORD')
        self.ssl_mode = os.getenv('DB_SSL_MODE', 'prefer')
        
        # Validate required configuration
        if not all([self.host, self.database, self.user, self.password]):
            raise ValueError("Missing required database configuration. Please check your .env file.")
    
    def get_connection_string(self, ssl_mode=None):
        """Return PostgreSQL connection string
        
        Args:
            ssl_mode (str): SSL mode for connection ('disable', 'allow', 'prefer', 'require', 'verify-ca', 'verify-full')
                           If None, uses the SSL mode from environment variables
        """
        if ssl_mode is None:
            ssl_mode = self.ssl_mode
        return f"host={self.host} port={self.port} dbname={self.database} user={self.user} password={self.password} sslmode={ssl_mode}"
