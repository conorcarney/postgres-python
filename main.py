#!/usr/bin/env python3
"""
PostgreSQL Python Application
A simple application demonstrating PostgreSQL database connectivity
"""

import sys
from database import DatabaseManager
import logging

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """Main application function"""
    try:
        # Initialize database manager
        db = DatabaseManager()
        
        # Test connection
        logger.info("Testing database connection...")
        if not db.test_connection():
            logger.error("Failed to connect to database. Please check your configuration.")
            sys.exit(1)
        
        logger.info("Database connection successful!")
        
        # Example queries
        run_example_queries(db)
        
    except Exception as e:
        logger.error(f"Application error: {e}")
        sys.exit(1)

def run_example_queries(db):
    """Run example database queries"""
    try:
        # Example 1: Get current timestamp
        logger.info("Example 1: Getting current timestamp...")
        result = db.execute_query("SELECT NOW() as current_time;")
        logger.info(f"Current time: {result[0]['current_time']}")
        
        # Example 2: Get database version
        logger.info("Example 2: Getting database version...")
        result = db.execute_query("SELECT version();")
        logger.info(f"Database version: {result[0]['version']}")
        
        # Example 3: List all tables (if any exist)
        logger.info("Example 3: Listing all tables...")
        result = db.execute_query("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public';
        """)
        
        if result:
            logger.info("Tables in database:")
            for table in result:
                logger.info(f"  - {table['table_name']}")
        else:
            logger.info("No tables found in the public schema")
        
        # Example 4: Create a sample table (optional)
        create_sample_table(db)
        
    except Exception as e:
        logger.error(f"Error running example queries: {e}")

def create_sample_table(db):
    """Create a sample table for demonstration"""
    try:
        logger.info("Example 4: Creating a sample table...")
        
        # Create table
        create_table_query = """
            CREATE TABLE IF NOT EXISTS sample_users (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """
        
        db.execute_update(create_table_query)
        logger.info("Sample table 'sample_users' created successfully")
        
        # Insert sample data
        insert_query = """
            INSERT INTO sample_users (name, email) 
            VALUES (%s, %s) 
            ON CONFLICT (email) DO NOTHING;
        """
        
        sample_data = [
            ("John Doe", "john@example.com"),
            ("Jane Smith", "jane@example.com"),
            ("Bob Johnson", "bob@example.com")
        ]
        
        for name, email in sample_data:
            db.execute_update(insert_query, (name, email))
        
        logger.info("Sample data inserted successfully")
        
        # Query the sample data
        result = db.execute_query("SELECT * FROM sample_users ORDER BY id;")
        logger.info("Sample users in database:")
        for user in result:
            logger.info(f"  ID: {user['id']}, Name: {user['name']}, Email: {user['email']}, Created: {user['created_at']}")
        
    except Exception as e:
        logger.error(f"Error creating sample table: {e}")

if __name__ == "__main__":
    main()
