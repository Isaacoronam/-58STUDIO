param(
    [string]$ProjectRoot = (Get-Location).Path
)
$ErrorActionPreference = "Stop"
$KitRoot = (Resolve-Path (Split-Path -Parent $MyInvocation.MyCommand.Path)).Path
$ProjectRoot = (Resolve-Path $ProjectRoot).Path

if ($KitRoot.TrimEnd('\') -ieq $ProjectRoot.TrimEnd('\')) {
    throw "El proyecto destino no puede ser la raíz del kit: $ProjectRoot"
}

function Copy-KitTree($Source, $Destination) {
    if (-not (Test-Path -LiteralPath $Source)) { throw "No existe el origen: $Source" }
    if (-not (Test-Path -LiteralPath $Destination)) { New-Item -ItemType Directory -Path $Destination -Force | Out-Null }
    Get-ChildItem -LiteralPath $Source -Force | ForEach-Object {
        $target = Join-Path $Destination $_.Name
        if ($_.PSIsContainer) {
            Copy-KitTree $_.FullName $target
        } else {
            if (Test-Path -LiteralPath $target) {
                $backup = "$target.58studio-backup"
                Copy-Item -LiteralPath $target -Destination $backup -Force
                Write-Host "Backup creado: $backup" -ForegroundColor Yellow
            }
            Copy-Item -LiteralPath $_.FullName -Destination $target -Force
        }
    }
}
Copy-KitTree (Join-Path $KitRoot ".opencode") (Join-Path $ProjectRoot ".opencode")
Copy-KitTree (Join-Path $KitRoot "shared") (Join-Path $ProjectRoot "shared")
Write-Host "Kit instalado en: $ProjectRoot" -ForegroundColor Green
Write-Host "Comprueba las rutas y conserva las copias .58studio-backup si existían archivos previos."
