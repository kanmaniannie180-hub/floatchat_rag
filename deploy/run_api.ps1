# Start the API on 127.0.0.1:8100 in mock mode, in the background.
# FLOATCHAT_API_TOKEN must already be set in this shell. No token is written anywhere.
. (Join-Path $PSScriptRoot 'common.ps1')

if (-not $env:FLOATCHAT_API_TOKEN) { throw 'Set FLOATCHAT_API_TOKEN in this shell first.' }
if (Get-Recorded 'api') { throw 'The API started by this script is already running.' }
if (Get-NetTCPConnection -State Listen -LocalPort 8100 -ErrorAction SilentlyContinue) { throw 'Port 8100 is in use.' }

# The child inherits this shell's environment: mock mode, no model key, no docs page.
$saved = @{}
foreach ($name in 'GEMINI_API_KEY', 'GOOGLE_API_KEY', 'FLOATCHAT_DOCS', 'FLOATCHAT_LLM') {
    $saved[$name] = [Environment]::GetEnvironmentVariable($name)
    [Environment]::SetEnvironmentVariable($name, $null)
}
$env:FLOATCHAT_LLM = 'mock'
try {
    $process = Start-Process -FilePath (Join-Path $Root '.venv\Scripts\python.exe') -WorkingDirectory $Root `
        -ArgumentList '-m', 'uvicorn', 'api.app:app', '--host', '127.0.0.1', '--port', '8100', '--no-proxy-headers' `
        -WindowStyle Hidden -PassThru `
        -RedirectStandardOutput (Join-Path $RunDir 'api.out.log') -RedirectStandardError (Join-Path $RunDir 'api.log')
}
finally {
    foreach ($name in $saved.Keys) { [Environment]::SetEnvironmentVariable($name, $saved[$name]) }
}
Save-Record 'api' $process

foreach ($i in 1..60) {
    if ((Get-Status 'GET' 'http://127.0.0.1:8100/health') -eq 200) { Write-Host 'API is up on 127.0.0.1:8100 (mock mode).'; exit 0 }
    Start-Sleep -Seconds 1
}
throw 'The API did not become healthy. See deploy\.run\api.log; is the database running?'
