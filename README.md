# NEURO AI

Premium AI workspace for ideas, writing, analysis and everyday work.

## Live application

https://1974qaz1974-coder.github.io/neuro-ai/

## Architecture

- **Frontend:** static, responsive HTML/CSS/JavaScript hosted on GitHub Pages.
- **Authentication and database:** Supabase Auth + PostgreSQL.
- **Private user data:** `public.profiles` and `public.chats`, protected with Row Level Security.
- **AI gateway:** Supabase Edge Function `neuro-chat`. It validates the signed-in user and calls the AI provider from the server. Provider keys are never shipped to the browser.
- **Deployment:** GitHub Actions workflow `.github/workflows/pages.yml`.
- **Quality checks:** `.github/workflows/quality.yml` validates required UI and JavaScript syntax.

## Required Supabase configuration

Project ref: `chbudsnqogacgkujzzcw`

Edge Function: `neuro-chat`

Required Edge Function secret:

- `OPENAI_API_KEY` — private OpenAI API key. Add it in Supabase Dashboard → Edge Functions → Secrets. Never put this value in `index.html`, GitHub, or a public environment variable.

Optional secret:

- `OPENAI_MODEL` — model identifier. If omitted, the function uses `gpt-4.1-mini`.

The Edge Function requires a valid Supabase user JWT (`verify_jwt = true)). Requests are additionally checked with Supabase Auth. The endpoint limits a conversation to 40 messages and 40,000 total characters.

## Local checks

The quality workflow runs:

1. Required site and interaction smoke checks.
2. Extraction of inline JavaScript.
3. JavaScript syntax validation with Node.js.

## Current product features

- Responsive premium landing page.
- Email/password registration and sign-in.
- Cloud profile and chat storage.
- Recent chat history and new conversation controls.
- Starter prompt cards that prefill the composer.
- AI request status and recovery of a prompt after a failed request.

## Before public commercial launch

- Verify that `OPENAI_API_KEY` exists in Supabase Edge Function secrets and perform an authenticated end-to-end AI request.
- Configure a privacy notice and terms that match the actual business operator, jurisdiction, data retention and provider arrangements.
- Decide commercial plans, usage quotas, billing provider and refund terms before enabling paid subscriptions.
- Enable leaked-password protection in Supabase Auth.
- Add browser-level end-to-end tests and operational monitoring.
