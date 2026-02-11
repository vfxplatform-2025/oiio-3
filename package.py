# -*- coding: utf-8 -*-
name = "oiio"
version = "3.0.3.0"

authors = ["OpenImageIO Developers"]
description = "OpenImageIO is a library for reading and writing images in many popular formats."

variants = [
    ["python-3.9",  "imath-3.1.9", "openvdb-11.0.0"],
    ["python-3.10", "imath-3.1.9", "openvdb-11.0.0"],
    ["python-3.10", "imath-3.2.0", "openvdb-11.0.0"],
    ["python-3.11", "imath-3.1.9", "openvdb-13.0.0"],
    ["python-3.11", "imath-3.2.0", "openvdb-13.0.0"],
    ["python-3.12", "imath-3.1.9", "openvdb-13.0.0"],
    ["python-3.12", "imath-3.2.0", "openvdb-13.0.0"],
    ["python-3.13", "imath-3.2.0", "openvdb-13.0.0"],
]

tools = [
    "iconvert",
    "idiff",
    "igrep",
    "iinfo",
    "maketx",
    "oiiotool",
    "testtex",
]

requires = [
    "zlib-1.2.13",
    "libpng-1.6.43",
    "libtiff-4.6.0",
    "openexr-3.3.3",
    "ocio-2.5.0",
    "boost-1.85.0",
    "freetype-2.13.2",
    "ffmpeg-6.1.1",
    "tbb-2022.2.0",
    "openjpeg2-2.5.0",
    "ptex-2.4.2",
    "qt-6.9.1",
    "blosc-1.21.5",
]

build_requires = [
    "cmake-3.26.5",
    "gcc-11.5.0",
    "ninja-1.11.1",
    "pybind11-2.11.1",
]

build_command = "python {root}/rezbuild.py {install}"

def commands():
    env.OIIO_ROOT = "{root}"
    env.OpenImageIO_ROOT = "{root}"
    env.CMAKE_PREFIX_PATH.append("{root}")
    env.PATH.append("{root}/bin")
    env.LD_LIBRARY_PATH.prepend("{root}/lib64")
    env.LIBRARY_PATH.prepend("{root}/lib64")
    env.CPATH.prepend("{root}/include")
    env.PKG_CONFIG_PATH.prepend("{root}/lib64/pkgconfig")
    py_pkg = resolve["python"]
    py_ver = f"{py_pkg.version.major}.{py_pkg.version.minor}"
    env.PYTHONPATH.prepend(f"{{root}}/lib64/python{py_ver}/site-packages")
