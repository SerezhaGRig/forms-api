# forms-api

An API that receives form submissions, stores them in DynamoDB and sends an email notification through [Brevo](https://www.brevo.com/). It runs on AWS Lambda behind API Gateway and is deployed with the Serverless Framework.

## API

### `POST /v1/send`

```bash
curl -X POST "https://<api-id>.execute-api.us-east-1.amazonaws.com/dev/v1/send" \
  -H "Content-Type: application/json" \
  -d '{"form_id": "contact", "form_fields": {"name": "Ann", "message": "Hello"}}'
```

| Field | Type | Description |
| --- | --- | --- |
| `form_id` | string, required | Which form was submitted. Cannot be empty. |
| `form_fields` | object, required | The submitted values. Any keys are accepted. |

| Status | Meaning |
| --- | --- |
| `200` | The form was saved and the email was sent. The body is `Success`. |
| `400` | The request body is invalid. The response body is a JSON list of validation errors. |
| `502` | Saving or sending failed. The form is saved before the email is sent, so it may already be stored. |

The endpoint has no authentication, and `200` and `400` responses can be read from any origin.

Only the `form_id` is logged, because the submitted values can contain personal information.

## Stored data

Each submission is one item in the `forms-api-forms-<stage>` table:

| Attribute | Description |
| --- | --- |
| `form_id` | Partition key, from the request |
| `id` | Sort key, a UUID generated for each submission |
| `form_fields` | The submitted values |
| `createdAt`, `updatedAt` | Unix time in seconds |

## Development

You need [uv](https://docs.astral.sh/uv/) and Python 3.14 or later.

```bash
uv sync
uv run pytest
uv run ruff check
uv run ruff format --check
uv run pyright
```

To fix lint and formatting problems automatically, run `uv run ruff check --fix` and then `uv run ruff format`.

The tests use mocks, so they need no AWS or Brevo credentials.

### Project layout

```
src/
  lambdas/         Lambda handlers
  schemas/         Request models (Pydantic)
  services/        Application logic
  integrations/    Brevo and DynamoDB clients
  utils/           Request validation
  tests/
  config.py        Settings, read from environment variables
  dependencies.py  Builds the services and their clients
serverless.yml     Function, table, permissions and environment variables
```

## Deployment

You need Node.js, AWS credentials, and access to the `serezha` organization in Serverless Framework v4.

### 1. Create the SSM parameters

Each stage needs its own set in `us-east-1`. For `dev`:

```bash
aws ssm put-parameter --region us-east-1 --type SecureString --name "/forms-api/email_key/dev" --value "<brevo-api-key>"
aws ssm put-parameter --region us-east-1 --type String --name "/forms-api/sender_email/dev" --value "<sender-address>"
aws ssm put-parameter --region us-east-1 --type String --name "/forms-api/to_email/dev" --value "<recipient-address>"
```

The sender address must be verified in Brevo. In Git Bash on Windows, run `export MSYS_NO_PATHCONV=1` first, or the parameter names are rewritten as file paths.

### 2. Deploy

```bash
npx serverless@4 deploy --stage dev
```

The stage defaults to `dev`. Parameters are read at deploy time, so deploy again after changing one.

The table is kept when the stack is removed. To deploy the same stage again afterwards, first delete or import the existing table.

### Environment variables

`serverless.yml` sets these on the Lambda function:

| Variable | Source |
| --- | --- |
| `DYNAMODB_TABLE` | `forms-api-forms-<stage>` |
| `EMAIL_KEY` | SSM `/forms-api/email_key/<stage>` |
| `SENDER_EMAIL` | SSM `/forms-api/sender_email/<stage>` |
| `TO_EMAIL` | SSM `/forms-api/to_email/<stage>` |

## Known limitations

- If the email fails after the form is saved, the caller gets a `502`. Retrying stores a second copy.
- `502` responses have no CORS headers, so browser code on another origin sees them as a network error.
