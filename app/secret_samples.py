"""Sample file for GitHub Advanced Security testing.

This repository intentionally contains non-secret placeholders that mirror
common secret-scanning formats. They are safe examples for a demo and
should never be used outside a test environment.
"""

AWS_ACCESS_KEY_ID = "AKIA-EXAMPLE"
AWS_SECRET_ACCESS_KEY = "example-secret-value"
GITHUB_PAT = "ghp_example_placeholder"
SLACK_TOKEN = "xoxb-example-token"
DATABASE_URL = "postgres://demo:example-password@db.example.internal:5432/app"
PRIVATE_KEY = """-----BEGIN EXAMPLE PRIVATE KEY-----
not-a-real-key-placeholder
-----END EXAMPLE PRIVATE KEY-----
"""


def build_demo_config():
    return {
        "aws_access_key_id": AWS_ACCESS_KEY_ID,
        "aws_secret_access_key": AWS_SECRET_ACCESS_KEY,
        "github_pat": GITHUB_PAT,
        "slack_token": SLACK_TOKEN,
        "database_url": DATABASE_URL,
        "private_key": PRIVATE_KEY,
    }


if __name__ == "__main__":
    print(build_demo_config())
