param(
    [string]$QuartoPath,
    [int]$Port = 4200,
    [switch]$NoBrowser
)
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
if (-not $QuartoPath) {
    $command = Get-Command quarto -ErrorAction SilentlyContinue
    $localPathFile = Join-Path $projectRoot '.website-local/quarto-path.txt'
    if ($command) {
        $QuartoPath = $command.Source
    } elseif (Test-Path -LiteralPath $localPathFile) {
        $QuartoPath = (Get-Content -Raw -LiteralPath $localPathFile).Trim()
    } else {
        throw 'Install Quarto from https://quarto.org/docs/get-started/ or pass -QuartoPath with the path to quarto.cmd.'
    }
}
Push-Location $projectRoot
try {
    $quartoArguments = @('preview', '--host', '127.0.0.1', '--port', "$Port")
    if ($NoBrowser) { $quartoArguments += '--no-browser' }
    & $QuartoPath @quartoArguments
    if ($LASTEXITCODE -ne 0) { throw 'Quarto preview failed.' }
} finally {
    Pop-Location
}
