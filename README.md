# Pemeriksaan repositori dan file executable

Jalankan skrip berikut di PowerShell dari dalam repositori Git. Skrip mencari root repositori, menampilkan status perubahan, memeriksa metadata dan SHA-256 executable (tanpa menjalankannya), lalu menampilkan isi direktori.

```powershell
$ErrorActionPreference = 'Stop'

$repoRoot = git rev-parse --show-toplevel
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($repoRoot)) {
    throw 'Folder saat ini bukan repositori Git.'
}

Push-Location $repoRoot
try {
    Write-Host "`n=== Status Git ==="
    git status --short
    if ($LASTEXITCODE -ne 0) {
        throw 'Gagal membaca status Git.'
    }

    $exePath = Join-Path $repoRoot 'CSB TikTok Ban Tool.exe'
    Write-Host "`n=== Metadata executable ==="
    if (Test-Path -LiteralPath $exePath -PathType Leaf) {
        Get-Item -LiteralPath $exePath |
            Select-Object Name, Length, CreationTimeUtc, LastWriteTimeUtc

        Write-Host "`n=== SHA-256 ==="
        Get-FileHash -LiteralPath $exePath -Algorithm SHA256 |
            Select-Object Algorithm, Hash, Path
    }
    else {
        Write-Warning "Executable tidak ditemukan: $exePath"
    }

    Write-Host "`n=== Isi direktori repositori ==="
    Get-ChildItem -LiteralPath $repoRoot -Force |
        Select-Object Name, Length, Mode
}
finally {
    Pop-Location
}
```

Skrip hanya membaca status Git, metadata, hash, dan daftar file. Skrip **tidak menjalankan** executable.