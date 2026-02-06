# oiio 3.0.3.0 (Major v3)

VFX Platform 2025 compatible build package for oiio.

## Package Information

- **Package Name**: oiio
- **Version**: 3.0.3.0
- **Major Version**: 3
- **Repository**: vfxplatform-2025/oiio-3
- **Description**: OpenImageIO is a library for reading and writing images in many popular formats.

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
oiio/
├── 3.0.3.0/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/oiio/3.0.3.0`

## Version Strategy

This repository contains **Major Version 3** of oiio. Different major versions are maintained in separate repositories:

- Major v3: `vfxplatform-2025/oiio-3`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
