# PowerShell helper to run Isode Omega as a background process and log output
param(
    [int]$Iterations = 100,
    [string]$LogFile = "isode_run.log"
)

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Definition
$python = Join-Path $scriptPath "..\.venv\Scripts\python.exe"
$main = Join-Path $scriptPath "main.py"

if (-Not (Test-Path $python)) {
    Write-Host "Virtualenv python not found at $python. Using system python." -ForegroundColor Yellow
    $python = "python"
}

$startInfo = New-Object System.Diagnostics.ProcessStartInfo
$startInfo.FileName = $python
$startInfo.Arguments = "`"$main`" --iterations $Iterations"
$startInfo.RedirectStandardOutput = $true
$startInfo.RedirectStandardError = $true
$startInfo.UseShellExecute = $false
$startInfo.CreateNoWindow = $true

$process = New-Object System.Diagnostics.Process
$process.StartInfo = $startInfo
$process.Start() | Out-Null

# Async logging
Start-Job -ScriptBlock {
    param($p, $log)
    while (-not $p.HasExited) {
        $out = $p.StandardOutput.ReadLine()
        if ($out) { Add-Content -Path $log -Value $out }
        Start-Sleep -Milliseconds 100
    }
    # capture remaining output
    while (-not $p.StandardOutput.EndOfStream) {
        $out = $p.StandardOutput.ReadLine()
        if ($out) { Add-Content -Path $log -Value $out }
    }
} -ArgumentList $process, (Join-Path $scriptPath $LogFile) | Out-Null

Write-Host "Isode Omega started (PID: $($process.Id)). Logging to $LogFile" -ForegroundColor Green
