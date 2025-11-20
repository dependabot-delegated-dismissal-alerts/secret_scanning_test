# Secret Scanning Test Repository

⚠️ **WARNING: This repository contains intentional test secrets for testing GitHub Secret Scanning dismissal alerts.**

## Purpose

This repository is designed to test GitHub's Secret Scanning feature and the dismissal alert workflow. All secrets contained here are **test/dummy credentials** and should never be used in production.

## Contents

### Test Files with Secrets

1. **credentials.js** - JavaScript configuration with various API keys and tokens
   - AWS credentials
   - GitHub tokens
   - Stripe API keys
   - Slack webhooks
   - NPM tokens
   - Azure storage keys
   - SendGrid API keys
   - Google API keys
   - Twilio credentials
   - And more...

2. **config.py** - Python configuration file
   - Database passwords
   - OpenAI/Anthropic API keys
   - OAuth credentials
   - JWT secrets
   - MongoDB/Redis credentials
   - Discord/Slack bot tokens
   - Payment gateway credentials

3. **.env.example** - Environment variables template
   - Database URLs with passwords
   - AWS keys
   - GitHub tokens
   - Various service API keys

4. **secrets.yaml** - Kubernetes secrets configuration
   - Base64 encoded secrets
   - Cloud provider credentials
   - API endpoints and keys

5. **docker-compose.yml** - Docker compose with embedded secrets
   - Database passwords
   - API keys
   - JWT secrets

## Expected Secret Scanning Alerts

When you push this code to GitHub, you should see alerts for:

- ✅ AWS Access Keys
- ✅ GitHub Personal Access Tokens
- ✅ Stripe API Keys
- ✅ Slack Tokens
- ✅ NPM Tokens
- ✅ SendGrid API Keys
- ✅ Google API Keys
- ✅ Twilio Credentials
- ✅ Azure Storage Keys
- ✅ Database Connection Strings
- ✅ JWT Secrets
- ✅ SSH Private Keys
- ✅ OAuth Client Secrets

## Testing Dismissal Workflow

### Steps to Test

1. **View Alerts**
   ```
   Go to: Repository > Security > Secret scanning alerts
   ```

2. **Dismiss an Alert**
   - Click on any alert
   - Click "Dismiss alert"
   - Select a reason:
     - False positive
     - Used in tests
     - Revoked
     - Won't fix
   - Add a comment explaining the dismissal
   - Click "Dismiss alert"

3. **Review Dismissed Alerts**
   - Filter alerts by "Closed"
   - Verify dismissal reason and comments
   - Test reopening alerts if needed

4. **Test Bulk Dismissal**
   - Select multiple alerts
   - Dismiss them together
   - Verify they all show the same dismissal reason

### API Testing

You can also test the GitHub API for secret scanning:

```bash
# List all secret scanning alerts
gh api repos/OWNER/REPO/secret-scanning/alerts

# Get a specific alert
gh api repos/OWNER/REPO/secret-scanning/alerts/ALERT_NUMBER

# Dismiss an alert
gh api repos/OWNER/REPO/secret-scanning/alerts/ALERT_NUMBER \
  -X PATCH \
  -F state=resolved \
  -F resolution=false_positive \
  -F resolution_comment="Test secret for development"
```

## Security Configuration

To enable Secret Scanning:
1. Go to Repository Settings > Security & analysis
2. Enable "Secret scanning"
3. Enable "Push protection" (optional, for blocking pushes with secrets)

## Important Notes

⚠️ **Do NOT use any of these secrets in production**
⚠️ **This is for testing purposes only**
⚠️ **All secrets are fake/example credentials**

## GitHub Actions

This repository includes a workflow (`.github/workflows/secret-scanning-test.yml`) that runs on push to demonstrate the integration with CI/CD.

## Related Documentation

- [GitHub Secret Scanning Documentation](https://docs.github.com/en/code-security/secret-scanning)
- [Managing Alerts from Secret Scanning](https://docs.github.com/en/code-security/secret-scanning/managing-alerts-from-secret-scanning)
- [Secret Scanning API](https://docs.github.com/en/rest/secret-scanning)

## License

This is a test repository. Use at your own risk.
