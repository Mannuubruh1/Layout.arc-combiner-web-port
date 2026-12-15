# Packaged runtime notices

Archive analysis and merging use the Python standard library. The rendered preview uses Pillow and texture2ddecoder. The optional Windows executable bundles these and runtime components; their license texts accompany the portable package in `licenses/`.

- **CPython 3.8.10** and included standard-library dependencies: Python Software Foundation License and the additional notices in `licenses/Python-LICENSE.txt`.
- **Tcl/Tk 8.6**: permissive Tcl/Tk terms; see `licenses/Tk-license.terms` and the Tcl/Tk notices in the Python license.
- **PyInstaller 6.11.1 bootloader**: GPL version 2 or later with the bootloader exception allowing bundled applications to use their own license. See `licenses/PyInstaller-COPYING.txt`.
- **OpenSSL**, bundled with Python's hashing extension: this product includes software developed by the OpenSSL Project for use in the OpenSSL Toolkit. This product includes cryptographic software written by Eric Young (eay@cryptsoft.com). The license and required acknowledgments are included in `licenses/Python-LICENSE.txt`.
- **Pillow 10.4.0**, its image codecs and included dependencies: see the complete Pillow license and bundled-library notices in `licenses/Pillow-LICENSE.txt`.
- **texture2ddecoder 1.0.6**: MIT License, Copyright (c) 2020 K0lb3. See `licenses/texture2ddecoder-LICENSE.txt`. This wrapper uses Perfare's Texture2DDecoder routines. BC1 punch-through alpha is applied separately by this application's preview code.

`oead` is used only as an optional independent development validator and is not bundled with the application. No SSBU game archives or assets are included in the portable package.
