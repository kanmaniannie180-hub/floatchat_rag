# Stop the tunnel and the API that run_tunnel.ps1 and run_api.ps1 started, and nothing else.
# The database, Streamlit and Docker containers are left alone.
. (Join-Path $PSScriptRoot 'common.ps1')

foreach ($name in 'tunnel', 'api') {                    # close the public door first
    $process = Get-Recorded $name
    if ($process) {
        # /T: the venv's python.exe starts the real interpreter as a child
        & taskkill.exe /PID $process.Id /T /F | Out-Null
        Write-Host "Stopped $name (process $($process.Id) and its children)."
    }
    else { Write-Host "No running $name was started by these scripts." }
    Remove-Item (Join-Path $RunDir "$name.json") -ErrorAction SilentlyContinue
}
