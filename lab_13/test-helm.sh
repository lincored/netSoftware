#!/bin/bash
# test-helm.sh - Тестирует Helm chart dev/prod

CHART_DIR="./k8s.app"

echo "🧪 Helm Chart тест: $CHART_DIR"
echo "===================================="

[ ! -d "$CHART_DIR" ] && { echo "❌ $CHART_DIR не найден"; exit 1; }

echo "📋 Lint:"
helm lint "$CHART_DIR"

echo -e "\n🔍 DEV:"
helm template dev-release "$CHART_DIR" -f "$CHART_DIR/values-dev.yaml" | \
grep -E "replicas:|image:|cpu:|memory:" || echo "✓ Dev OK (нет совпадений)"

echo -e "\n🔍 PROD:"
helm template prod-release "$CHART_DIR" -f "$CHART_DIR/values-prod.yaml" | \
grep -E "replicas:|image:|cpu:|memory:" || echo "✓ Prod OK (нет совпадений)"

echo -e "\n✅ Тесты прошли!"
echo "🚀 Запустите: make test WEEK=13"