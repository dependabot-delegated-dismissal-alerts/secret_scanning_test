"""
Python configuration file with various secrets for testing
WARNING: These are test secrets only - never use in production
"""

import os

class Config:
    # Database credentials
    DB_HOST = "localhost"
    DB_USER = "admin"
    DB_PASSWORD = "SuperSecret123!@#"
    DB_NAME = "testdb"
    
    # API Keys
    OPENAI_API_KEY = "sk-proj-1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOP"
    ANTHROPIC_API_KEY = "sk-ant-api03-1234567890abcdefghijklmnopqrstuvwxyz"
    
    # OAuth credentials
    GOOGLE_CLIENT_ID = "123456789012-abcdefghijklmnopqrstuvwxyz.apps.googleusercontent.com"
    GOOGLE_CLIENT_SECRET = "GOCSPX-1234567890abcdefghijklmno"
    
    # JWT Secret
    JWT_SECRET_KEY = "super-secret-jwt-key-that-should-never-be-exposed-12345"
    
    # Redis credentials
    REDIS_URL = "redis://:mypassword@localhost:6379/0"
    
    # MongoDB connection
    MONGO_URI = "mongodb+srv://admin:MyP@ssw0rd@cluster0.mongodb.net/mydb?retryWrites=true&w=majority"
    
    # Slack Bot Token
    SLACK_BOT_TOKEN = "xoxb-1234567890-1234567890123-abcdefghijklmnopqrstuvwx"
    
    # Discord Bot Token
    DISCORD_BOT_TOKEN = "MTIzNDU2Nzg5MDEyMzQ1Njc4OTA.GaBcDe.FgHiJkLmNoPqRsTuVwXyZaBcDeFgHiJkLmNoPqRs"
    
    # Encryption keys
    ENCRYPTION_KEY = "0123456789abcdef0123456789abcdef"
    AES_SECRET = "ThisIsA32ByteSecretKeyForAES256"
    
    # Third-party services
    CLOUDINARY_URL = "cloudinary://123456789012345:AbCdEfGhIjKlMnOpQrStUvWx@cloud-name"
    SENTRY_DSN = "https://1234567890abcdef@o123456.ingest.sentry.io/1234567"
    
    # Payment gateway
    PAYPAL_CLIENT_ID = "AaBbCcDdEeFfGgHhIiJjKkLlMmNnOoPpQqRrSsTtUuVvWwXxYyZz012345678901"
    PAYPAL_SECRET = "EFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
    
    # Algolia credentials
    ALGOLIA_APP_ID = "ABC123DEF456"
    ALGOLIA_API_KEY = "1234567890abcdefghijklmnopqrstuvwxyz1234"
    
    # Private key (RSA)
    RSA_PRIVATE_KEY = """-----BEGIN PRIVATE KEY-----
MIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQC1234567890abc
defghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ
-----END PRIVATE KEY-----"""

# Environment-specific configuration
DEVELOPMENT = {
    'SECRET_KEY': 'dev-secret-key-12345',
    'DEBUG': True,
    'API_ENDPOINT': 'http://localhost:8000/api'
}

PRODUCTION = {
    'SECRET_KEY': 'prod-secret-key-abcdef-should-be-in-env',
    'DEBUG': False,
    'API_ENDPOINT': 'https://api.production.com'
}
