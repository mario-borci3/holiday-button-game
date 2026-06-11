# Build Holiday Button Game executable with bundled images and icon
# Put this script in the same folder as buttongame.py

$ErrorActionPreference = "Stop"

# Go to the folder this script is in
Set-Location $PSScriptRoot

# If this folder is named "buttongame", use the parent folder name for the exe
$currentFolder = Split-Path -Leaf (Get-Location)
$parentFolder = Split-Path -Leaf (Split-Path -Parent (Get-Location))

if ($currentFolder -eq "buttongame") {
    $exeName = $parentFolder
} else {
    $exeName = $currentFolder
}

Write-Host "Building executable named: $exeName"

# Make sure required files exist
if (!(Test-Path ".\buttongame.py")) {
    throw "Could not find buttongame.py in this folder."
}

if (!(Test-Path ".\icon.png")) {
    throw "Could not find icon.png in this folder."
}

# Install PyInstaller if missing
python -m PyInstaller --version > $null 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "PyInstaller not found. Installing..."
    python -m pip install pyinstaller
}

# Make sure Pillow exists
python -c "from PIL import Image" > $null 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "Pillow not found. Installing..."
    python -m pip install pillow
}

# Convert icon.png to icon.ico using Pillow
$iconPython = @"
from PIL import Image

img = Image.open("icon.png").convert("RGBA")
img.save(
    "icon.ico",
    sizes=[
        (256, 256),
        (128, 128),
        (64, 64),
        (48, 48),
        (32, 32),
        (16, 16),
    ],
)

print("Created icon.ico from icon.png")
"@

$iconPython | Set-Content -Path ".\make_icon.py"
python ".\make_icon.py"
Remove-Item ".\make_icon.py"

# Build add-data arguments for all image files in the main folder
$addDataArgs = @()

$imageExtensions = @("*.png", "*.jpg", "*.jpeg", "*.gif", "*.webp")

foreach ($ext in $imageExtensions) {
    Get-ChildItem -File -Filter $ext | ForEach-Object {
        $addDataArgs += "--add-data"
        $addDataArgs += "$($_.Name);."
    }
}

# Bundle popup7 folder if it exists
if (Test-Path ".\popup7") {
    $addDataArgs += "--add-data"
    $addDataArgs += "popup7;popup7"
} else {
    Write-Host "Warning: popup7 folder not found."
}

# Build the exe
python -m PyInstaller `
    --onefile `
    --windowed `
    --clean `
    --noconfirm `
    --name "$exeName" `
    --icon "icon.ico" `
    @addDataArgs `
    buttongame.py

Write-Host ""
Write-Host "Done."
Write-Host "Your exe should be here:"
Write-Host "$PSScriptRoot\dist\$exeName.exe"