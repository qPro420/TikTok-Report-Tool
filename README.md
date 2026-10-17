<<<<<<< HEAD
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
=======
# CSB TIKTOK BAN TOOL - TikTok Mass Report Bot

TUTORIAL:

Report the person first in order to create the Request URL in "Inspect Element"


MUST be in Network tab in Inspect Element in order to get Request URL (https://imgur.com/a/7LPxSRB)


Click Submit and the Request URL should look something like this ( https://imgur.com/a/9d4nBtE )


Copy the Request URL and make sure it's the right one by pasting the url in your browser. It should say "Thank you for your feedback"


Paste the request URL in the CSB TikTok Ban Tool and hit enter


You should get a bunch of "Thank you for your feedback" messages as the software will send the request over and over again.  Make sure you're using a VPN in case you get IP banned for sending all of these requests.



-----------------------
For Further Help, DM qPro#0001 on Discord.
>>>>>>> d1478afcbeeb60fc5404fedc53a84cef3aeee1f1
