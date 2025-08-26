# PostgreSQL Python Application

A simple Python application that demonstrates how to connect to a hosted PostgreSQL database.

## Features

- Secure database connection management
- Connection pooling and context managers
- Environment-based configuration
- Comprehensive error handling
- Example CRUD operations
- Logging for debugging and monitoring

## Setup

1. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Configure database connection:**

   - Copy `env.example` to `.env`
   - Update the `.env` file with your PostgreSQL database credentials:
     ```
     # For AWS RDS, use the endpoint from RDS console
     DB_HOST=your-rds-endpoint.region.rds.amazonaws.com
     DB_PORT=5432
     DB_NAME=your_database_name
     DB_USER=your_master_username
     DB_PASSWORD=your_master_password
     DB_SSL_MODE=prefer
     ```

3. **Run the application:**
   ```bash
   python main.py
   ```

## Project Structure

- `main.py` - Main application entry point
- `database.py` - Database connection and operation management
- `config.py` - Configuration management
- `requirements.txt` - Python dependencies
- `env.example` - Environment variables template
- `.env` - Your actual environment variables (create this file)
- `AWS_RDS_SETUP.md` - Detailed AWS RDS setup guide

## Usage Examples

The application includes several example operations:

1. **Testing connection** - Verifies database connectivity
2. **Getting database info** - Retrieves version and timestamp
3. **Listing tables** - Shows all tables in the public schema
4. **Creating sample data** - Demonstrates table creation and data insertion

## Database Operations

The `DatabaseManager` class provides methods for:

- `test_connection()` - Test database connectivity
- `execute_query(query, params)` - Execute SELECT queries
- `execute_update(query, params)` - Execute INSERT/UPDATE/DELETE queries
- `get_connection()` - Context manager for connections
- `get_cursor()` - Context manager for cursors

## Security Notes

- Never commit your `.env` file to version control
- Use environment variables for sensitive configuration
- Consider using connection pooling for production applications
- Implement proper authentication and authorization in your database

## Troubleshooting

- Ensure your PostgreSQL server allows connections from your IP
- Check that your database credentials are correct
- Verify that the database exists and the user has proper permissions
- Check firewall settings if connection fails
