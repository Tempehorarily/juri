#!/usr/bin/env bash
# Usage: tools/practices.sh <repo_dir>  -> evidence for maturity practices P1-P7 and real-test count. Reads files only.
r=$1
G=(-rIl --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=dist --exclude-dir=build --exclude-dir=vendor --exclude-dir=.next --exclude-dir=docs --exclude='*.md' --exclude='*.lock' --exclude='package-lock.json' --exclude='*.min.js' --exclude='*.json')
show(){ printf "%s: " "$1"; shift; grep "${G[@]}" -E "$@" "$r" 2>/dev/null | sed "s#$r/##" | head -3 | tr '\n' ' '; echo; }
show "P1 rate-limit(inbound)" 'express-rate-limit|slowapi|Limiter\(|throttle:|tower_governor|RateLimiter::for|flask_limiter|rateLimit\(|limit_req|RateLimitMiddleware|governor::'
show "P2 headers/csrf" 'helmet|Content-Security-Policy|X-Content-Type-Options|X-Frame-Options|csrf|SecureHeaders|secure_headers'
show "P3 schema-validation" 'zod|joi|yup|ajv|valibot|pydantic|BaseModel|class-validator|Validator::make|->validate\(|marshmallow|serde::Deserialize|validator\.'
show "P4a logger" 'winston|pino|morgan|structlog|logging\.getLogger|tracing::|slog\.|monolog|Log::|logger\.(info|warn|error)'
show "P4b central-error-handler" 'exception_handler|errorhandler|app\.use\(\s*\(err|\(err, req, res, _?next\)|withExceptions|ErrorBoundary|IntoResponse for|ControllerAdvice|recover\('
show "P7 health" '"/health|/healthz|/up"|/health|/healthz|/readyz|/ping'
echo "P6 ci-runs-tests:"; grep -rIl -E 'npm (run )?(test|lint)|pytest|cargo test|go test|flutter test|gradlew.*test|phpunit|vitest|jest|ruff|eslint' "$r"/.github/workflows 2>/dev/null | head -3
echo "P5 tests: files / cases / asserts / template-only"
T=$(find "$r" -type f \( -name '*.test.*' -o -name '*.spec.*' -o -name 'test_*.py' -o -name '*_test.go' -o -name '*_test.dart' -o -path '*/tests/*' -o -path '*/test/*' -o -name '*Test.kt' -o -name '*Test.java' \) -not -path '*/node_modules/*' -not -path '*/vendor/*' -not -path '*/.git/*' -not -path '*/fixtures/*' -not -name '*.json' -not -name '*.png')
echo "$T" | grep -c . ; [ -n "$T" ] && { echo "$T" | xargs grep -hE '^\s*(it|test)\(|def test_|#\[test\]|#\[tokio::test\]|@Test|testWidgets|^func Test|void test' 2>/dev/null | wc -l; echo "$T" | xargs grep -hE 'expect\(|assert|assertEquals|assertThat|\.should|expect_|assert_' 2>/dev/null | wc -l; echo "$T" | grep -ci -E 'ExampleTest|example_test|placeholder|sample\.test'; }
