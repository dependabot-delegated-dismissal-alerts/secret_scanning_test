// Test file for secret scanning alerts
// DO NOT use these in production - these are intentionally exposed test secrets

const config = {
  // AWS credentials
  aws_access_key_id: "AKIAIOSFODNN7EXAMPLE",
  aws_secret_access_key: "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
  
  // GitHub Personal Access Token (classic format)
  github_token: "ghp_1234567890abcdefghijklmnopqrstuvwxyzAB",
  
  // Stripe API Key
  stripe_secret_key: "sk_live_51234567890abcdefghijklmnopqrstuvwxyz1234567890abcdefghijklmnop",
  
  // Slack Webhook
  slack_webhook: "https://hooks.slack.com/services/T00000000/B00000000/XXXXXXXXXXXXXXXXXXXXXXXX",
  
  // Generic API Token
  api_token: "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c",
  
  // Database connection string
  database_url: "postgresql://user:password123@localhost:5432/mydb",
  
  // Private SSH Key (partial)
  ssh_private_key: `-----BEGIN RSA PRIVATE KEY-----
MIIEpAIBAAKCAQEA1234567890abcdefghijklmnopqrstuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890+/=
-----END RSA PRIVATE KEY-----`,
  
  // NPM Token
  npm_token: "npm_1234567890abcdefghijklmnopqrstuvwxyz",
  
  // Azure Storage Account Key
  azure_storage_key: "DefaultEndpointsProtocol=https;AccountName=mystorageaccount;AccountKey=abcdefghijklmnopqrstuvwxyz1234567890ABCDEFGHIJKLMNOPQRSTUVWXYZ==;EndpointSuffix=core.windows.net",
  
  // SendGrid API Key
  sendgrid_api_key: "SG.1234567890abcdefghijklmn.opqrstuvwxyz1234567890ABCDEFGHIJKLMNOPQRST",
  
  // Google Cloud API Key
  google_api_key: "AIzaSyDaGmWKa4JsXZ-HjGw7ISLn_3namBGewQe",
  
  // Twilio credentials
  twilio_account_sid: "AC1234567890abcdefghijklmnopqrstuv",
  twilio_auth_token: "1234567890abcdefghijklmnopqrstuv",
  
  // Mailgun API Key
  mailgun_api_key: "key-1234567890abcdefghijklmnopqrstuv",
  
  // Facebook Access Token
  facebook_token: "EAACEdEose0cBAaBCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890",
};

module.exports = config;
