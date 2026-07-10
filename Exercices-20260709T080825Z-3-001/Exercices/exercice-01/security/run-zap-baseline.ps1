param(
  [string]$TargetUrl = "http://host.docker.internal:8000",
  [string]$ReportName = "zap-baseline.html"
)

$ErrorActionPreference = "Stop"

New-Item -ItemType Directory -Force -Path "reports" | Out-Null

docker run --rm `
  -v "${PWD}/reports:/zap/wrk:rw" `
  ghcr.io/zaproxy/zaproxy:stable `
  zap-baseline.py `
  -t $TargetUrl `
  -r $ReportName

Write-Host "Rapport ZAP genere : reports/$ReportName"
