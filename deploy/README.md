# Deployment: this machine, through a Cloudflare quick tunnel

Only the **API** is published. The Streamlit app stays on 127.0.0.1:8501 and no router port is opened: the
tunnel is an outgoing connection from this machine. It is reachable **only while this machine is on**,
awake and online, with the API and the tunnel running.

The language model is a **mock**: answers carry real evidence and data values, but the answer text is a
placeholder. Read the limitations below before sharing the address.

## Deployment status

**Local verification done on 2026-12-16. The public tunnel is not verified.**

- **Checked on `http://127.0.0.1:8100`** (API started by `run_api.ps1`, mock mode, throwaway token): no token
  gives 401, a wrong token 401, the right token 200 on `/answer`; `/docs` and `/openapi.json` give 404;
  `/health` returns only `status` and `llm`; the API's processes have no `GEMINI_API_KEY`.
- **Not checked through a public address.** Cloudflare issued tunnel addresses, but on the runs that reached
  the check the name did not resolve from this machine (once the test script's backup lookup also failed a
  certificate check), and one request for a tunnel was refused with status 429. The cause is not known. Do not
  rely on the public address until the four rule checks have passed through it.
- **`.env` and the model key.** Connecting to the database now loads only the database settings from `.env`.
  Started with `FLOATCHAT_LLM=live`, the API does load `GEMINI_API_KEY` from it; that is expected.
  `run_api.ps1` always starts in mock mode.

## Once

```powershell
winget install --id Cloudflare.cloudflared --exact
```

Set up `.venv`, the models, the search index, `.env` (database passwords) and the database data as in the
main [README](../README.md#%EF%B8%8F-running-the-application).

## Each time, in this order (PowerShell, from the repository root)

1. **Set the API token in the environment, not in a file.** It is not the Gemini key; make a new random
   value and keep it in a password manager if callers need it again.

   ```powershell
   $env:FLOATCHAT_API_TOKEN = .venv\Scripts\python -c "import secrets; print(secrets.token_urlsafe(32))"
   ```

2. **Start the database.**

   ```powershell
   docker compose up -d --wait
   ```

3. **Start the API on 8100 in mock mode.** The script removes any model key from the API's environment.

   ```powershell
   .\deploy\run_api.ps1
   ```

4. **Start the tunnel** to `http://127.0.0.1:8100`. It prints the public address.

   ```powershell
   .\deploy\run_tunnel.ps1
   ```

5. **The address changes every time the tunnel restarts.** Give callers the new one each time.

Callers send `Authorization: Bearer <token>` to `POST /answer`. To use the local app against the same API,
start it in a shell that has the same token:

```powershell
.venv\Scripts\python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
```

**Stop** the tunnel and the API (the database, Streamlit and containers are left running):

```powershell
.\deploy\stop.ps1
```

Logs are in `deploy\.run\` (not in git). The API log holds no question text or token.

## Known limitations

- **The tunnel address changes** on every restart.
- **The machine must be on**, awake and online. Sleep or a restart ends the service; nothing restarts it.
- **All users share one token.** It cannot be revoked for one person: change it and restart the API.
- **Rate limits are per tunnel address.** Every request reaches the API from the local cloudflared
  process, so all callers count as one client: 10 questions per minute between them, and **one user's bad
  tokens (5 in a minute) block everyone**, including anyone who merely finds the address.
- **No uptime guarantee.** Cloudflare offers quick tunnels for testing, with none, and can end them.
- **Cloudflare sees the traffic.** HTTPS ends at Cloudflare, so it can read questions, answers and the
  token. `/health` is open to anyone with the address.
- **Mixed questions (manual and data in one question) are not answered correctly.** On the 12 v2 mixed
  questions (live run with Gemini, 2026-12-16, graded by Annie Darling): **0 were fully correct, 5 partly
  correct, 4 wrongly declined as whole questions, and 3 declined as designed, 2 of those with the wrong
  reason.** Grades: `eval/grading_2c_v2.md`.
- **The 12 v2 set is now used.** Its questions, answers and grades have been seen, so it cannot measure any
  fix. Measuring a fix needs a new set, written and committed before the fix is run on it.
- The other limitations (answer checks, unchecked labels) are in the main
  [README](../README.md#%EF%B8%8F-known-limitations).
