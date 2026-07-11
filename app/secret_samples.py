"""Sample file for GitHub Advanced Security testing.

This repository intentionally contains non-secret placeholders that mirror
common secret-scanning formats. They are safe examples for a demo and
should never be used outside a test environment.
"""

AWS_ACCESS_KEY_ID = "AKIAQWERTYUIOPASDFG"
AWS_SECRET_ACCESS_KEY = "hN9kYv8Xw3RzPqLm2JfGt6AsD4eBcVuI7oPxZr1M"
GITHUB_PAT = "ghp_A1b2C3d4E5f6G7h8I9j0K1LmNoPqRsTuVwXyZ123"
SLACK_TOKEN = "xoxb-9876543210987-1234567890123-aBcDeFgHiJkLmNoPqRsTuVwX"
DATABASE_URL = "postgres://demo_user:Sup3rFakeP@ssw0rd!@db.demo.internal:5432/appdb"

PRIVATE_KEY = """-----BEGIN RSA PRIVATE KEY-----
MIIEpAIBAAKCAQEAwKqV5k3dHj9N7vY8mLpQ2sWxR4cBnA6dE8gKjTn2yPmVqLrT
a7GvR5oN2mQ8dLpKzYbHsUeNxJwF4vQ9mLc7XnRwT6yPvHfDgAqL8mNxYeRtPzKs
WqDf8LmJrTyUvQeNpHsKzRwMvBcTgLpQ9wXeAsDfGhJkLzXcVbNmQwErTyUiOpAs
DfGhJkLzXcVbNmQwErTyUiOpAsDfGhJkLzXcVbNmQwErTyUiOpAsDfGhJkLzXcVbN
mQIDAQABAoIBAQC7fNqLx9dWk2vTz3pYrJh8LmNxQwErTyUiOpAsDfGhJkLzXcVb
-----END RSA PRIVATE KEY-----"""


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
