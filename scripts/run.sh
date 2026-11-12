#!/usr/bin/env bash
# ---
# title: run
# description: 예제 폴더의 C++·TypeScript·Java·Python 소스를 자동 감지해 main 또는 test 모드로 빌드·실행하는 다국어 통합 실행기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-06'
# updated_date: '2026-11-06'
# ---
# ==============================================================================
# 다국어 통합 예제 실행기 (Universal Multi-Language Runner)
# 공식 런타임 표준:
#   - TypeScript 7.x (ESNext / ts-node)
#   - Java 25 LTS (OpenJDK 25 / 26)
#   - Python 3.15.1 / 3.14 (Python.org 공식 릴리즈)
#   - C++17 / C++20 (Clang++ / G++)
#
# 사용법:
#   ./scripts/run.sh <예제_폴더_경로>          # main 실행
#   ./scripts/run.sh <예제_폴더_경로> --test   # test 실행
# ==============================================================================

set -e  # ---- 1

export PATH="/opt/homebrew/opt/openjdk/bin:/opt/homebrew/bin:$PATH"

if [ -z "$1" ]; then
    echo "Usage: $0 <path_to_example_dir> [--test]"
    echo "Example: $0 tracks/03_refactoring_2nd/01_first_example/01_theater_statement --test"
    exit 1
fi

TARGET_DIR="$1"
MODE="main"
if [ "$2" == "--test" ] || [ "$2" == "-t" ] || [ "$2" == "test" ]; then
    MODE="test"
fi

if [ ! -d "$TARGET_DIR" ]; then
    echo "❌ Error: Directory '$TARGET_DIR' does not exist."
    exit 1
fi

cd "$TARGET_DIR"
echo "📂 Working directory: $(pwd)"
echo "🎯 Mode: $MODE"

# 1. C++ Detection (.cpp)
if [ -f "${MODE}.cpp" ] || [ -f "main.cpp" ]; then  # ---- 2
    BIN_NAME="build_runner_tmp.out"
    CXX_WRAPPER="$(dirname "$0")/cxx_wrapper.sh"  # ---- 3
    CXX_CMD="g++"
    if [ -f "$CXX_WRAPPER" ]; then
        CXX_CMD="$CXX_WRAPPER g++"
    fi
    
    if [ "$MODE" == "test" ] && [ -f "test.cpp" ] && [ -f "main.cpp" ]; then
        echo "🔷 Detected C++ Test: bundling main.cpp + test.cpp"
        WRAPPER_CPP="bundled_test_runner_tmp.cpp"
        cat << 'EOF' > "$WRAPPER_CPP"  # ---- 4
#define main main_app_disabled_for_test
#include "main.cpp"
#undef main
#include "test.cpp"
EOF
        $CXX_CMD -std=c++17 "$WRAPPER_CPP" -o "$BIN_NAME" 2>/dev/null || \
        $CXX_CMD -std=c++17 "$WRAPPER_CPP" -lgtest -lgtest_main -pthread -o "$BIN_NAME"  # ---- 5
        rm -f "$WRAPPER_CPP"
    else
        SRC_FILE="${MODE}.cpp"
        if [ ! -f "$SRC_FILE" ]; then SRC_FILE="main.cpp"; fi
        echo "🔷 Detected C++ source: $SRC_FILE"
        $CXX_CMD -std=c++17 "$SRC_FILE" -o "$BIN_NAME" 2>/dev/null || \
        $CXX_CMD -std=c++17 "$SRC_FILE" -lgtest -lgtest_main -pthread -o "$BIN_NAME"
    fi

    ./"$BIN_NAME"
    rm -f "$BIN_NAME"
    exit 0
fi

# 2. TypeScript / JavaScript Detection (.ts / .js)
if [ -f "${MODE}.ts" ] || [ -f "main.ts" ]; then
    SRC_FILE="${MODE}.ts"
    if [ ! -f "$SRC_FILE" ]; then SRC_FILE="main.ts"; fi
    echo "🟨 Detected TypeScript source: $SRC_FILE"
    TS_RUNNER=$(which ts-node 2>/dev/null || echo "/opt/homebrew/bin/ts-node")
    node "$TS_RUNNER" "$SRC_FILE"
    exit 0
fi

# 3. Java Detection (.java)
JAVA_FILE=""
if [ "$MODE" == "test" ]; then
    JAVA_FILE=$(ls *Test*.java 2>/dev/null | head -n 1 || true)
    if [ -z "$JAVA_FILE" ] && [ -f "test.java" ]; then JAVA_FILE="test.java"; fi
else
    JAVA_FILE=$(ls *Main*.java 2>/dev/null | head -n 1 || true)
    if [ -z "$JAVA_FILE" ] && [ -f "main.java" ]; then JAVA_FILE="main.java"; fi
fi

if [ -n "$JAVA_FILE" ] && [ -f "$JAVA_FILE" ]; then
    echo "☕ Detected Java source: $JAVA_FILE"
    CLASS_NAME=$(basename "$JAVA_FILE" .java)
    javac -encoding UTF-8 *.java
    java -ea "$CLASS_NAME"  # ---- 6
    rm -f *.class
    exit 0
fi

# 4. Python Detection (.py)
if [ -f "${MODE}.py" ] || [ -f "main.py" ] || [ -f "test_main.py" ]; then
    SRC_FILE="${MODE}.py"
    if [ "$MODE" == "test" ] && [ -f "test_main.py" ]; then
        SRC_FILE="test_main.py"
    elif [ ! -f "$SRC_FILE" ]; then
        SRC_FILE="main.py"
    fi
    echo "🐍 Detected Python source: $SRC_FILE"
    python3 "$SRC_FILE"
    exit 0
fi

echo "❌ Error: No runnable source code (.cpp, .ts, .java, .py) found in '$TARGET_DIR'."
exit 1

# ======== 노트 ========
# 1 set -e 만 쓴다
#   설명: -u 와 pipefail 이 없다. 인자 없이 부르면 첫 검사 `[ -z "$1" ]` 가 사용법을 출력하고 exit 1 한다.
#   개념: set -e (명령이 실패하면 즉시 종료)
# 2 언어 감지 순서가 곧 우선순위
#   설명: C++, TypeScript, Java, Python 순으로 첫 번째로 맞는 분기가 실행하고 exit 0 한다. 한 폴더에 여러 언어 파일이 있으면 앞 언어만 실행된다. 테스트 모드라도 main.cpp 만 있으면 C++ 분기로 들어간다.
# 3 래퍼 경로가 cd 뒤에 계산된다
#   설명: 위에서 이미 `cd "$TARGET_DIR"` 했기 때문에 $0 이 ./scripts/run.sh 같은 상대 경로면 dirname 이 예제 폴더 기준으로 해석돼 -f 검사가 실패하고, 조용히 래퍼 없는 g++ 로 폴백한다. scripts/test.sh 는 절대 경로로 부르므로 래퍼가 쓰인다.
#   관련: scripts/cxx_wrapper.sh, scripts/test.sh
# 4 main.cpp 와 test.cpp 를 한 번역 단위로 묶기
#   설명: main 을 main_app_disabled_for_test 로 치환한 채 main.cpp 를 include 하고, #undef 한 뒤 test.cpp 를 include 한다. 앱의 main 은 비활성화되고 테스트 쪽 main(또는 gtest_main)이 진입점이 된다. 임시 파일은 컴파일 직후 지운다.
#   개념: 번역 단위
# 5 GoogleTest 는 두 번째 시도에서만 링크
#   설명: 먼저 gtest 없이 컴파일하고(stderr 는 버린다), 실패하면 -lgtest -lgtest_main -pthread 를 붙여 다시 컴파일한다. 첫 시도의 오류 메시지는 보이지 않는다.
# 6 java -ea
#   설명: Java 의 assert 문은 -ea 없이는 무시되므로 단언문 기반 테스트가 실제로 검사되게 켠다. 실행 뒤 *.class 를 지운다.
