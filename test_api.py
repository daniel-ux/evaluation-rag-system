#!/usr/bin/env python3
"""
Text2SQL评估系统API测试脚本
"""
import requests
import json
import time

API_BASE_URL = "http://localhost:5000/api"

def test_health_check():
    """测试健康检查接口"""
    print("测试健康检查接口...")
    try:
        response = requests.get(f"{API_BASE_URL}/health")
        if response.status_code == 200:
            print("✓ 健康检查通过")
            print(f"响应: {response.json()}")
            return True
        else:
            print(f"✗ 健康检查失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ 健康检查异常: {e}")
        return False

def test_get_test_data():
    """测试获取测试数据接口"""
    print("\n测试获取测试数据接口...")
    try:
        response = requests.get(f"{API_BASE_URL}/test-data")
        if response.status_code == 200:
            data = response.json()
            print("✓ 获取测试数据成功")
            print(f"数据条数: {data['count']}")
            return True
        else:
            print(f"✗ 获取测试数据失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ 获取测试数据异常: {e}")
        return False

def test_evaluate_single():
    """测试单个SQL评估接口"""
    print("\n测试单个SQL评估接口...")
    try:
        test_data = {
            "question": "List all actors with their IDs and names.",
            "predicted_sql": "SELECT actor_id, first_name, last_name FROM actor;",
            "ground_truth_sql": "SELECT actor_id, first_name, last_name FROM actor;"
        }
        
        response = requests.post(
            f"{API_BASE_URL}/evaluate-sql",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✓ 单个SQL评估成功")
            print(f"完全匹配: {data['sql_accuracy']['exact_match']}")
            print(f"语义相似度: {data['sql_accuracy']['semantic_score']:.4f}")
            return True
        else:
            print(f"✗ 单个SQL评估失败: {response.status_code}")
            print(f"错误信息: {response.text}")
            return False
    except Exception as e:
        print(f"✗ 单个SQL评估异常: {e}")
        return False

def test_evaluate_batch():
    """测试批量评估接口"""
    print("\n测试批量评估接口...")
    try:
        test_data = {
            "evaluations": [
                {
                    "question": "List all actors with their IDs and names.",
                    "predicted_sql": "SELECT actor_id, first_name, last_name FROM actor;",
                    "ground_truth_sql": "SELECT actor_id, first_name, last_name FROM actor;"
                },
                {
                    "question": "Add a new actor named 'John Doe'.",
                    "predicted_sql": "INSERT INTO actor (first_name, last_name) VALUES ('John', 'Doe');",
                    "ground_truth_sql": "INSERT INTO actor (first_name, last_name) VALUES ('John', 'Doe');"
                }
            ]
        }
        
        response = requests.post(
            f"{API_BASE_URL}/evaluate-batch",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✓ 批量评估成功")
            print(f"总评估数: {data['summary']['total_evaluations']}")
            print(f"完全匹配率: {data['summary']['exact_match_rate']:.4f}")
            print(f"平均语义相似度: {data['summary']['average_semantic_score']:.4f}")
            return True
        else:
            print(f"✗ 批量评估失败: {response.status_code}")
            print(f"错误信息: {response.text}")
            return False
    except Exception as e:
        print(f"✗ 批量评估异常: {e}")
        return False

def main():
    """主测试函数"""
    print("=== Text2SQL评估系统API测试 ===")
    print("请确保后端服务已启动 (python start_backend.py)")
    print("等待5秒后开始测试...")
    time.sleep(5)
    
    tests = [
        test_health_check,
        test_get_test_data,
        test_evaluate_single,
        test_evaluate_batch
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        time.sleep(1)  # 避免请求过快
    
    print(f"\n=== 测试结果 ===")
    print(f"通过: {passed}/{total}")
    print(f"成功率: {(passed/total)*100:.1f}%")
    
    if passed == total:
        print("🎉 所有测试通过！")
    else:
        print("❌ 部分测试失败，请检查后端服务")

if __name__ == "__main__":
    main()
