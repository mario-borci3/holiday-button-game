# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['buttongame.py'],
    pathex=[],
    binaries=[],
    datas=[('d_button.png', '.'), ('icon.png', '.'), ('l_button.png', '.'), ('popup1.gif', '.'), ('popup2.gif', '.'), ('popup3.gif', '.'), ('popup4.gif', '.'), ('popup5.gif', '.'), ('popup6.gif', '.'), ('popup7', 'popup7')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Holiday Button Game',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['icon.ico'],
)
