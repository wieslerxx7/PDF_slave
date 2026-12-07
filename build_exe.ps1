param(
    [ValidateSet('OneFile', 'OneDir')]
    [string]$Mode = 'OneFile',
    [string]$PythonPath = "$env:LOCALAPPDATA\PDF_slave-build-venv\Scripts\python.exe"
)

$ErrorActionPreference = 'Stop'
if (-not (Test-Path -LiteralPath $PythonPath -PathType Leaf)) {
    throw "Build Python not found: $PythonPath"
}

$buildDir = Join-Path $PSScriptRoot 'build'
$distDir = if ($Mode -eq 'OneFile') { Join-Path $PSScriptRoot 'dist' } else { Join-Path $buildDir 'onedir' }
$workDir = Join-Path $buildDir "work-$Mode"
$previousPath = $env:PATH

Push-Location -LiteralPath $PSScriptRoot
try {
    $pythonBase = & $PythonPath -c "import sys; print(sys.base_prefix)"
    if ($LASTEXITCODE -ne 0) {
        throw 'Cannot locate the base Python installation.'
    }
    $libraryBin = Join-Path $pythonBase 'Library\bin'
    if (Test-Path -LiteralPath $libraryBin -PathType Container) {
        $env:PATH = "$libraryBin;$env:PATH"
    }

    & $PythonPath -c "import struct, tkinter, pypdfium2, PyInstaller; assert struct.calcsize('P') == 8, '64-bit Python required'"
    if ($LASTEXITCODE -ne 0) {
        throw 'Build Python needs 64-bit tkinter, pypdfium2, and PyInstaller.'
    }

    $pyinstallerArgs = @(
        '-m', 'PyInstaller',
        '--noconfirm', '--clean',
        '--name', 'PDF_slave',
        '--distpath', $distDir,
        '--workpath', $workDir,
        '--specpath', $buildDir,
        '--collect-all', 'pypdfium2_raw',
        '--collect-data', 'docx'
    )
    if ($Mode -eq 'OneFile') {
        $pyinstallerArgs += @('--onefile', '--windowed')
    } else {
        $pyinstallerArgs += @('--onedir', '--console')
    }
    $pyinstallerArgs += 'pdf_gui.py'

    & $PythonPath @pyinstallerArgs
    if ($LASTEXITCODE -ne 0) {
        throw "PyInstaller failed with exit code $LASTEXITCODE."
    }

    $outputPath = if ($Mode -eq 'OneFile') {
        Join-Path $distDir 'PDF_slave.exe'
    } else {
        Join-Path (Join-Path $distDir 'PDF_slave') 'PDF_slave.exe'
    }
    if (-not (Test-Path -LiteralPath $outputPath -PathType Leaf)) {
        throw "Build finished without expected executable: $outputPath"
    }
    Write-Output "Built: $outputPath"
} finally {
    $env:PATH = $previousPath
    Pop-Location
}