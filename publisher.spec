# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['publisher.py'],
    pathex=[],
    binaries=[],
    datas=[('ico', 'ico')],
    hiddenimports=['encodings'],  # Принудительно добавляем модуль кодировок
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
    name='ZakazuhaPublisher',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=r'C:\Users\Public\ZakazuhaTemp',  # Фикс для путей с кириллицей
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['ico/app.ico'],
)