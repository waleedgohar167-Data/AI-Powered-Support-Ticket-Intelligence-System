# Anthropic API Configuration

The Block 03 intelligence layer uses Anthropic's Python SDK and Messages API structured JSON output. The model identifier is configurable; the current project default is `claude-sonnet-5-5`.

## Local setup (Windows PowerShell)

1. Install updated project dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

2. Open the existing local `.env` file. Do not overwrite it if it already contains your database configuration.

   ```powershell
   notepad .env
   ```

3. Set these values in `.env` using an authorized, approved credential. Do not paste the secret into chat or source code:

   ```dotenv
   AI_PROVIDER=anthropic
   ANTHROPIC_API_KEY=your_authorized_anthropic_api_key
   ANTHROPIC_MODEL=claude-sonnet-5-5
   AI_TIMEOUT_SECONDS=35
   AI_MAX_TOKENS=900
   ```

4. Save `.env`, restart Uvicorn, and submit one synthetic test ticket.

## Security

- `.env` is ignored by Git. Commit `.env.example`, never `.env`.
- Do not add API keys to PowerShell commands, screenshots, logs, README files, or GitHub.
- Use organization-approved credentials and follow the provider/account owner's authorization and data-handling rules.
- Use synthetic sample messages for development; do not send real customer personal or payment data during this assessment.
- The generated response is a draft only. The application does not send messages to customers or perform account/payment actions.

## Provider failure behavior

Ticket intake is persisted before calling Anthropic. If the API key is missing, the model is unavailable, the request times out, or the response fails validation, the API still retains the ticket and returns it with `analysis_status: "failed"`, `needs_human_review: true`, and a neutral review draft. No fake classification is stored.

## Model configuration

Change `ANTHROPIC_MODEL` in `.env` only to a model identifier enabled for the authorized API account. The code does not hard-code model availability beyond the configurable default.
