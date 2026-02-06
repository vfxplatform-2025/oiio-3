# -*- coding: utf-8 -*-
"""
oiio rezbuild.py - OpenImageIO rez variants 기반 빌드
REZ 환경변수로 하드코딩 제거
"""
import os
import sys
import shutil
import subprocess


def run_cmd(cmd, cwd=None):
    """명령 실행"""
    print(f"[RUN] {cmd}  (cwd={cwd})")
    subprocess.run(
        ["bash", "-lc", cmd],
        cwd=cwd,
        check=True,
    )


def clean_build_dir(path):
    """빌드 디렉토리 클린업 (*.rxt, variant.json 보존)"""
    if os.path.isdir(path):
        print(f"Cleaning build directory (preserving .rxt/.json): {path}")
        for item in os.listdir(path):
            if item.endswith(".rxt") or item == "variant.json":
                continue
            full = os.path.join(path, item)
            if os.path.isdir(full):
                shutil.rmtree(full)
            else:
                os.remove(full)


def clean_install_dir(path):
    """설치 디렉토리 제거"""
    if os.path.isdir(path):
        print(f"Removing install directory: {path}")
        shutil.rmtree(path)


def build(source_path, build_path, install_path_env, targets):
    name = os.environ.get("REZ_BUILD_PROJECT_NAME", "oiio")
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION")
    if not version:
        sys.exit("REZ_BUILD_PROJECT_VERSION not set")

    # Python 버전 (rez variant가 제공)
    py_major = os.environ.get("REZ_PYTHON_MAJOR_VERSION", "3")
    py_minor = os.environ.get("REZ_PYTHON_MINOR_VERSION", "13")
    py_version = f"{py_major}.{py_minor}"
    print(f"Building OpenImageIO for Python {py_version}")

    # Python executable (REZ_PYTHON_ROOT 활용)
    python_root = os.environ.get("REZ_PYTHON_ROOT", "")
    python_exe = os.path.join(python_root, "bin", "python3") if python_root else ""
    if not python_exe or not os.path.exists(python_exe):
        python_exe = shutil.which("python3") or sys.executable
        print(f"Warning: Rez Python not found, using: {python_exe}")
    else:
        print(f"Using Python: {python_exe}")

    # variant subpath
    variant_subpath = os.environ.get("REZ_BUILD_VARIANT_SUBPATH", "")

    # 소스 디렉토리
    src_dir = os.path.join(source_path, f"source/OpenImageIO-{version}")
    if not os.path.isdir(src_dir):
        raise FileNotFoundError(f"Source not found: {src_dir}")

    # 빌드/설치 디렉토리 준비
    clean_build_dir(build_path)
    os.makedirs(build_path, exist_ok=True)

    install_root = install_path_env
    if "install" in targets:
        install_root = f"/core/Linux/APPZ/packages/{name}/{version}/{variant_subpath}"
        clean_install_dir(install_root)
        os.makedirs(install_root, exist_ok=True)

    # 의존 패키지 CMAKE_PREFIX_PATH 구성
    dep_env_vars = [
        "REZ_ZLIB_ROOT",
        "REZ_LIBPNG_ROOT",
        "REZ_LIBTIFF_ROOT",
        "REZ_OPENEXR_ROOT",
        "REZ_IMATH_ROOT",
        "REZ_OCIO_ROOT",
        "REZ_BOOST_ROOT",
        "REZ_PYBIND11_ROOT",
        "REZ_FREETYPE_ROOT",
        "REZ_FFMPEG_ROOT",
        "REZ_TBB_ROOT",
        "REZ_OPENJPEG2_ROOT",
        "REZ_PTEX_ROOT",
        "REZ_QT_ROOT",
        "REZ_OPENVDB_ROOT",
        "REZ_BLOSC_ROOT",
        "REZ_PYTHON_ROOT",
    ]
    prefix_paths = [os.environ.get(v, "") for v in dep_env_vars if os.environ.get(v)]
    cmake_prefix = ";".join(prefix_paths)

    # Python 라이브러리/헤더 경로
    python_lib = ""
    for libname in (f"libpython{py_version}.so", f"libpython{py_version}m.so"):
        candidate = os.path.join(python_root, "lib", libname)
        if os.path.exists(candidate):
            python_lib = candidate
            break

    python_include = ""
    for incdir in (f"python{py_version}", f"python{py_version}m"):
        candidate = os.path.join(python_root, "include", incdir)
        if os.path.isdir(candidate):
            python_include = candidate
            break

    # TBB 경로 (oneAPI 구조)
    tbb_root = os.environ.get("REZ_TBB_ROOT", "")
    tbb_dir = os.path.join(tbb_root, "lib", "cmake", "tbb") if tbb_root else ""

    # Qt 경로
    qt_root = os.environ.get("REZ_QT_ROOT", "")

    # CXX_FLAGS 구성
    cxx_flags_parts = [
        "-DTBB_SUPPRESS_DEPRECATED_MESSAGES=1",
        "-DTBB_PREVIEW_GLOBAL_CONTROL=1",
    ]
    if tbb_root:
        tbb_oneapi_include = os.path.join(tbb_root, "include", "oneapi")
        if os.path.isdir(tbb_oneapi_include):
            cxx_flags_parts.append(f"-I{tbb_oneapi_include}")
    cxx_flags = " ".join(cxx_flags_parts)

    # CMake 구성
    cmake_args = [
        f"cmake {src_dir}",
        f"-DCMAKE_INSTALL_PREFIX={install_root}",
        "-DCMAKE_BUILD_TYPE=Release",
        "-DBUILD_SHARED_LIBS=ON",
        f'-DCMAKE_PREFIX_PATH="{cmake_prefix}"',
        f"-DCMAKE_CXX_FLAGS='{cxx_flags}'",
        "-G Ninja",
        # Python 바인딩
        "-DUSE_PYTHON=ON",
        f"-DPython_EXECUTABLE={python_exe}",
        # 기능 설정
        "-DOIIO_BUILD_TESTS=OFF",
        "-DOIIO_BUILD_TOOLS=ON",
        "-DUSE_OPENEXR=ON",
        "-DUSE_BZIP2=ON",
        "-DUSE_PNG=ON",
        "-DUSE_JPEG=ON",
        "-DUSE_TIFF=ON",
        "-DUSE_ZLIB=ON",
        "-DUSE_WEBP=ON",
        "-DUSE_FREETYPE=ON",
        "-DUSE_FFMPEG=ON",
        "-DUSE_OPENJPEG=ON",
        "-DUSE_PTEX=ON",
        "-DUSE_OPENVDB=ON",
        "-DUSE_TBB=ON",
        # 비활성화
        "-DUSE_LIBHEIF=OFF",
        "-DUSE_LIBUHDR=OFF",
        "-DUSE_DCMTK=OFF",
        "-DUSE_LIBRAW=OFF",
        "-DUSE_OPENCV=OFF",
        "-DOpenImageIO_BUILD_MISSING_DEPS=OFF",
    ]

    if python_lib:
        cmake_args.append(f"-DPython_LIBRARY={python_lib}")
    if python_include:
        cmake_args.append(f"-DPython_INCLUDE_DIR={python_include}")
    if tbb_root:
        cmake_args.append(f"-DTBB_ROOT={tbb_root}")
    if tbb_dir and os.path.isdir(tbb_dir):
        cmake_args.append(f"-DTbb_DIR={tbb_dir}")
    if qt_root and os.path.isdir(os.path.join(qt_root, "lib", "cmake", "Qt6")):
        cmake_args.append(f"-DQt6_DIR={qt_root}/lib/cmake/Qt6")

    # Configure -> Build -> Install
    run_cmd(" ".join(cmake_args), cwd=build_path)
    run_cmd("cmake --build . --parallel", cwd=build_path)

    if "install" in targets:
        run_cmd("cmake --install .", cwd=build_path)

        # package.py 복사 (버전 루트에 1개)
        server_base = f"/core/Linux/APPZ/packages/{name}/{version}"
        os.makedirs(server_base, exist_ok=True)
        dst_pkg = os.path.join(server_base, "package.py")
        print(f"Copying package.py -> {dst_pkg}")
        shutil.copy(os.path.join(source_path, "package.py"), dst_pkg)

        # 빌드 마커
        marker = os.path.join(build_path, "build.rxt")
        print(f"Touching build marker: {marker}")
        open(marker, "a").close()

    print(f"oiio-{version} (Python {py_version}) build/install complete: {install_root}")


if __name__ == "__main__":
    build(
        source_path      = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path       = os.environ["REZ_BUILD_PATH"],
        install_path_env = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets          = sys.argv[1:],
    )
