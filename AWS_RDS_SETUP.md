# AWS RDS PostgreSQL Setup Guide

This guide explains how to connect your Python application to an AWS RDS PostgreSQL database.

## 🔍 Finding Your RDS Connection Details

### Method 1: AWS Console

1. **Log into AWS Console** → Go to **RDS** service
2. **Select your PostgreSQL instance** from the list
3. **Click on the instance name** to view details
4. **Go to "Connectivity & security" tab** to find:
   - **Endpoint**: `your-db.abc123.us-east-1.rds.amazonaws.com` (this is your `DB_HOST`)
   - **Port**: Usually `5432` for PostgreSQL
   - **DB name**: The database name you specified when creating the instance

### Method 2: AWS CLI

```bash
# List all RDS instances
aws rds describe-db-instances

# Get specific instance details
aws rds describe-db-instances --db-instance-identifier your-db-instance-name
```

## 📋 Required Information

You'll need these details from your RDS instance:

| Field         | Description     | Example                                   |
| ------------- | --------------- | ----------------------------------------- |
| `DB_HOST`     | RDS endpoint    | `mydb.abc123.us-east-1.rds.amazonaws.com` |
| `DB_PORT`     | Database port   | `5432`                                    |
| `DB_NAME`     | Database name   | `mydatabase`                              |
| `DB_USER`     | Master username | `postgres` or your custom username        |
| `DB_PASSWORD` | Master password | Your secure password                      |

## 🔧 Configuration Steps

1. **Copy the environment template:**

   ```bash
   cp env.example .env
   ```

2. **Update `.env` with your RDS details:**

   ```env
   DB_HOST=mydb.abc123.us-east-1.rds.amazonaws.com
   DB_PORT=5432
   DB_NAME=mydatabase
   DB_USER=postgres
   DB_PASSWORD=your_secure_password
   ```

3. **Test the connection:**
   ```bash
   python main.py
   ```

## 🔒 Security Considerations

### VPC and Security Groups

- Ensure your RDS instance is in a **VPC** with proper security groups
- **Security Group Rules** should allow inbound connections on port `5432` from:
  - Your application server's IP
  - Your development machine's IP (for testing)
  - Or use a bastion host for secure access

### SSL Connection (Recommended)

For production, consider enabling SSL connections. Update your connection string in `config.py`:

```python
def get_connection_string(self):
    """Return PostgreSQL connection string with SSL"""
    return f"host={self.host} port={self.port} dbname={self.database} user={self.user} password={self.password} sslmode=require"
```

## 🚨 Common Issues & Solutions

### 1. Connection Timeout

- **Check Security Groups**: Ensure port 5432 is open
- **Check VPC**: Make sure your application can reach the RDS instance
- **Check Subnet Groups**: Verify RDS is in the correct subnets

### 2. Authentication Failed

- **Verify credentials**: Double-check username and password
- **Check user permissions**: Ensure the user has proper database access

### 3. Database Not Found

- **Verify database name**: Check the exact database name in RDS
- **Check user permissions**: User must have access to the specific database

## 🔧 Advanced Configuration

### Connection Pooling for Production

For production applications, consider using connection pooling:

```python
# Add to requirements.txt
psycopg2-pool==1.1
```

### Environment-Specific Configuration

You can create different `.env` files for different environments:

- `.env.development`
- `.env.staging`
- `.env.production`

## 📊 Monitoring

Monitor your RDS instance using:

- **CloudWatch**: Database metrics and logs
- **RDS Performance Insights**: Query performance analysis
- **RDS Enhanced Monitoring**: Detailed OS metrics

## 💡 Best Practices

1. **Use IAM Database Authentication** when possible
2. **Enable automated backups** and point-in-time recovery
3. **Use Multi-AZ deployment** for production
4. **Monitor connection counts** and performance
5. **Use parameter groups** for database tuning
6. **Enable encryption at rest** and in transit
