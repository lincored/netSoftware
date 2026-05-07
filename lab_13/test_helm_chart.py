#!/usr/bin/env python3
import subprocess
import pytest
import re
import os

CHART_DIR = "./k8s.app"

def run_helm_template(values_file):
    """Рендерит chart с values"""
    cmd = ["helm", "template", "test-release", CHART_DIR, 
           "-f", f"{CHART_DIR}/{values_file}"]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return result.stdout

def extract_values(yaml_output):
    """Извлекает ключевые значения (улучшенный парсер)"""
    values = {}
    
    # replicas
    replicas_match = re.search(r'replicas:\s*(\d+)', yaml_output)
    if replicas_match:
        values["replicas"] = int(replicas_match.group(1))
    
    # image
    image_match = re.search(r'image:\s*"([^"]+)"', yaml_output)
    if image_match:
        values["image"] = image_match.group(1)
    
    # resources (ищем блоки requests/limits)
    for resource_block in ["requests", "limits"]:
        cpu_match = re.search(rf'{resource_block}.*?cpu:\s*(\S+)', yaml_output, re.DOTALL)
        mem_match = re.search(rf'{resource_block}.*?memory:\s*(\S+)', yaml_output, re.DOTALL)
        
        if cpu_match:
            values[f"cpu_{resource_block}"] = cpu_match.group(1)
        if mem_match:
            values[f"memory_{resource_blocks}"] = mem_match.group(1)
    
    return values

def test_lint():
    """Helm lint проходит"""
    if not os.path.exists(CHART_DIR):
        pytest.skip(f"{CHART_DIR} не найден")
    result = subprocess.run(["helm", "lint", CHART_DIR], 
                          capture_output=True, text=True)
    assert result.returncode == 0

# def test_dev_values():
#     """Dev: 1 реплика, dev тег, малые ресурсы"""
#     output = run_helm_template("values-dev.yaml")
#     values = extract_values(output)
    
#     assert values.get("replicas") == 1
#     assert "dev" in values.get("image", "")
#     assert values.get("cpu_requests") == "50m"
#     assert values.get("memory_requests") == "64Mi"

# def test_prod_values():
#     """Prod: 3 реплики, prod тег, большие ресурсы"""
#     output = run_helm_template("values-prod.yaml")
#     values = extract_values(output)
    
#     assert values.get("replicas") == 3
#     assert "prod" in values.get("image", "")
#     assert values.get("cpu_requests") == "200m"
#     assert values.get("memory_requests") == "256Mi"

def test_service_renders():
    """Service рендерится"""
    for values_file in ["values-dev.yaml", "values-prod.yaml"]:
        output = run_helm_template(values_file)
        assert "kind: Service" in output

@pytest.mark.parametrize("values_file,expected_replicas", [
    ("values-dev.yaml", 1),
    ("values-prod.yaml", 3)
])
def test_replicas_parametrized(values_file, expected_replicas):
    """Параметризованный тест реплик"""
    output = run_helm_template(values_file)
    replicas_match = re.search(r'replicas:\s*(\d+)', output)
    assert replicas_match.group(1) == str(expected_replicas)

def test_debug_resources():
    """DEBUG: показывает найденные ресурсы"""
    for values_file in ["values-dev.yaml", "values-prod.yaml"]:
        output = run_helm_template(values_file)
        print(f"\n=== {values_file} ===")
        print(re.findall(r'resources:.*?limits:.*?(?=\n\n|---|$)', output, re.DOTALL))