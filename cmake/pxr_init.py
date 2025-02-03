# Installed as pxr/__init__.py by the pxr-tf wheel only; as usd-core does, it points Windows to the wheels' DLLs.
import os
import sys

if sys.platform == "win32":
    _libs = os.path.join(os.path.dirname(os.path.realpath(__file__)), ".libs")
    if os.path.isdir(_libs):
        # Read by Tf's WindowsImportWrapper, around every extension module import.
        os.environ["PXR_USD_WINDOWS_DLL_PATH"] = os.pathsep.join(
            filter(None, [_libs, os.environ.get("PXR_USD_WINDOWS_DLL_PATH")]))
        # For interpreters that still search PATH, such as Anaconda's.
        os.environ["PATH"] = _libs + os.pathsep + os.environ.get("PATH", "")
    del _libs

del os, sys
