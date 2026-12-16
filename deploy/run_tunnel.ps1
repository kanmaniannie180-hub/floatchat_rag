# Publish the local API through a Cloudflare quick tunnel. Anyone with the address can reach it.
# Start the API first (run_api.ps1). No token is needed or stored here.
. (Join-Path $PSScriptRoot 'common.ps1')

if (Get-Recorded 'tunnel') { throw 'The tunnel started by this script is already running.' }
# Publish only an API that refuses strangers and has no docs page.
$status = Get-Status 'POST' 'http://127.0.0.1:8100/answer'
if ($status -ne 401) { throw "Not starting the tunnel: POST /answer without a token gave $status, expected 401." }
$status = Get-Status 'GET' 'http://127.0.0.1:8100/docs'
if ($status -ne 404) { throw "Not starting the tunnel: /docs gave $status, expected 404." }

$cloudflared = (Get-Command cloudflared -ErrorAction SilentlyContinue).Source
if (-not $cloudflared) { $cloudflared = Join-Path ${env:ProgramFiles(x86)} 'cloudflared\cloudflared.exe' }
$log = Join-Path $RunDir 'tunnel.log'
Remove-Item $log -ErrorAction SilentlyContinue
$process = Start-Process -FilePath $cloudflared -ArgumentList 'tunnel', '--no-autoupdate', '--url', 'http://127.0.0.1:8100' `
    -WindowStyle Hidden -PassThru -RedirectStandardError $log -RedirectStandardOutput (Join-Path $RunDir 'tunnel.out.log')
Save-Record 'tunnel' $process

foreach ($i in 1..60) {
    $found = Select-String -Path $log -Pattern 'https://[a-z0-9-]+\.trycloudflare\.com' -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($found) { Write-Host "Public address: $($found.Matches[0].Value)"; exit 0 }
    Start-Sleep -Seconds 1
}
throw 'No public address appeared. See deploy\.run\tunnel.log, then run stop.ps1.'
