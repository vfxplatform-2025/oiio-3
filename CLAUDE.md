# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is an OpenImageIO 3.0.3.0 package for the Rez packaging system. The repository contains build configuration for creating a production-ready OpenImageIO installation with VFX pipeline integration.

## Architecture

**Rez Package Structure**:
- `package.py`: Rez package definition with dependencies and tools configuration
- `rezbuild.py`: Main build script handling CMake configuration and installation  
- `get_source.sh`: Source download and extraction script
- `source/`: Contains OpenImageIO source code (downloaded via get_source.sh)
- `build/`: CMake build directory with generated files

**Build System**:
- Uses CMake with Ninja generator for fast parallel builds
- Installs to `/core/Linux/APPZ/packages/oiio/3.0.3.0` in production
- Supports extensive image format ecosystem including OpenEXR, TIFF, PNG, WebP, FFmpeg
- Includes Python bindings and command-line tools

**Key Dependencies**:
- Core imaging: zlib, libpng, libtiff, openexr, imath  
- Color management: ocio (OpenColorIO)
- Performance: boost, tbb (Intel TBB)
- Python integration: pybind11, python-3.13.2
- Video support: ffmpeg
- Volume data: openvdb, blosc
- Texture: ptex

## Build Commands

**Standard Build**:
```bash
# Get source code
bash get_source.sh

# Build and install (using Rez environment)
rez-build --install
```

**Development Commands**:
```bash
# Configure only
python rezbuild.py

# Build without install
python rezbuild.py build

# Force rebuild (cleans build directory except build.rxt)
python rezbuild.py install
```

**Using the Package**:
```bash
# Load OpenImageIO environment
rez-env oiio

# Use with Python
rez-env oiio python
>>> import OpenImageIO as oiio
```

## Important Build Notes

- Build script preserves `build.rxt` file when cleaning build directory
- CMake automatically detects available dependencies from Rez environment variables
- OpenVDB and OpenColorIO support enabled via automatic detection
- Disabled features: LIBHEIF, LIBUHDR, DCMTK, LIBRAW, OPENCV (due to complexity/licensing)
- Python bindings installed to `lib64/python3.13/site-packages`

## Tools Provided

The package installs these command-line tools:
- `iconvert`: Format conversion and metadata modification
- `idiff`: Image comparison
- `igrep`: Search images for metadata
- `iinfo`: Display image information
- `maketx`: Create texture maps
- `oiiotool`: Command-line image processing
- `testtex`: Texture testing utility