#!/usr/bin/env bash
set -e

version="${REZ_BUILD_PROJECT_VERSION:-$(basename "$(pwd)" | cut -d- -f2)}"
archive="v${version}.tar.gz"
url="https://github.com/OpenImageIO/oiio/archive/refs/tags/${archive}"

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source_root="${script_dir}/source"
src_archive="${source_root}/${archive}"
src_dir="${source_root}/OpenImageIO-${version}"

mkdir -p "${source_root}"
cd "${source_root}"

# 1) 다운로드
if [ ! -f "${archive}" ]; then
  echo "⏳ Downloading OpenImageIO ${version}..."
  curl -fL -o "${archive}" "${url}"
else
  echo "✅ ${archive} already exists."
fi

# 2) 기존 소스 삭제 & 압축 풀기
rm -rf "${src_dir}"
echo "📂 Extracting ${archive} → ${source_root}"
tar -xzf "${archive}"

# 3) 압축 풀린 디렉터리가 예상한 이름인지 확인
if [ ! -d "${src_dir}" ]; then
  echo "❌ Expected directory not found: ${src_dir}"
  exit 1
fi

echo "✅ Source ready at: ${src_dir}"

