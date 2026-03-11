# 🚀 Bloqueur de Pub Spotify Ultra-Optimisé (Méthode Hosts)
# Cette méthode bloque les serveurs de pub directement dans Windows. 
# Consommation CPU/RAM : 0% (aucune application ne tourne en arrière-plan).

$hostsPath = "C:\Windows\System32\drivers\etc\hosts"
$adDomains = @(
    "0.0.0.0 adserver.adtechus.com",
    "0.0.0.0 ads-fa.spotify.com",
    "0.0.0.0 analytics.spotify.com",
    "0.0.0.0 audio-ak-spotify-com.akamaized.net",
    "0.0.0.0 b.scorecardresearch.com",
    "0.0.0.0 bounceexchange.com",
    "0.0.0.0 bs.serving-sys.com",
    "0.0.0.0 content.bitsontherun.com",
    "0.0.0.0 core.insightexpressai.com",
    "0.0.0.0 crashdump.spotify.com",
    "0.0.0.0 d2gi794rl0y7u.cloudfront.net",
    "0.0.0.0 d3rt1990lpmkn.cloudfront.net",
    "0.0.0.0 doubleclick.net",
    "0.0.0.0 ds.serving-sys.com",
    "0.0.0.0 googleads.g.doubleclick.net",
    "0.0.0.0 googleadservices.com",
    "0.0.0.0 gtm.oas-pivotal.com",
    "0.0.0.0 log.spotify.com",
    "0.0.0.0 media-match.com",
    "0.0.0.0 omaze.com",
    "0.0.0.0 pagead2.googlesyndication.com",
    "0.0.0.0 partner.googleadservices.com",
    "0.0.0.0 pubads.g.doubleclick.net",
    "0.0.0.0 redirector.gvt1.com",
    "0.0.0.0 s0.2mdn.net",
    "0.0.0.0 securepubads.g.doubleclick.net",
    "0.0.0.0 spclient.wg.spotify.com",
    "0.0.0.0 v.jwpcdn.com",
    "0.0.0.0 video-ad-stats.googlesyndication.com",
    "0.0.0.0 weblb-wg.gslb.spotify.com",
    "0.0.0.0 www.omaze.com"
)

Write-Host "--- Configuration du Bloqueur Spotify ---" -ForegroundColor Cyan

# 1. Verification des privileges admin
if (-not ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Write-Host "ERREUR : Tu dois executer PowerShell en tant qu'ADMINISTRATEUR." -ForegroundColor Red
    return
}

# 2. Sauvegarde du fichier hosts original
$backupPath = "$hostsPath.bak"
if (-not (Test-Path $backupPath)) {
    Copy-Item $hostsPath $backupPath
    Write-Host "Sauvegarde creee : $backupPath" -ForegroundColor Green
}

# 3. Ajout des domaines au fichier hosts
$currentHosts = Get-Content $hostsPath
$needsUpdate = $false

foreach ($domain in $adDomains) {
    if ($currentHosts -notcontains $domain) {
        Add-Content $hostsPath ("`n" + $domain)
        $needsUpdate = $true
    }
}

if ($needsUpdate) {
    Write-Host "R Domaines publicitaires bloques avec succes !" -ForegroundColor Green
    Write-Host "Vidage du cache DNS..." -ForegroundColor Yellow
    ipconfig /flushdns
}
else {
    Write-Host "Le bloqueur est deja configure." -ForegroundColor Cyan
}

Write-Host "`n--- TERMINE ---" -ForegroundColor Cyan
Write-Host "Relance Spotify pour appliquer les changements."
