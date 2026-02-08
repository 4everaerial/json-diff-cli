#!/usr/bin/env python3
"""
Test script for JSON Diff CLI
"""

import subprocess
import json
import sys
import os

def run_command(cmd):
    """Run a command and return its output"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return result.returncode, result.stdout, result.stderr
    except Exception as e:
        return -1, "", str(e)

def test_basic_diff():
    """Test basic diff functionality"""
    print("Testing basic diff...")
    cmd = f"python json_diff_cli.py test_data/example1.json test_data/example2.json"
    returncode, stdout, stderr = run_command(cmd)
    
    if returncode == 2:  # Different files
        print("✅ Basic diff test passed")
        return True
    else:
        print(f"❌ Basic diff test failed: returncode={returncode}, stderr={stderr}")
        return False

def test_summary_format():
    """Test summary format output"""
    print("Testing summary format...")
    cmd = f"python json_diff_cli.py --format summary test_data/example1.json test_data/example2.json"
    returncode, stdout, stderr = run_command(cmd)
    
    if returncode == 2 and "summary" in stdout:
        print("✅ Summary format test passed")
        return True
    else:
        print(f"❌ Summary format test failed: returncode={returncode}, stdout={stdout}, stderr={stderr}")
        return False

def test_identical_files():
    """Test identical file detection"""
    print("Testing identical file detection...")
    cmd = f"python json_diff_cli.py test_data/example1.json test_data/example1.json"
    returncode, stdout, stderr = run_command(cmd)
    
    if returncode == 0:  # Identical files
        print("✅ Identical files test passed")
        return True
    else:
        print(f"❌ Identical files test failed: returncode={returncode}, stderr={stderr}")
        return False

def test_error_handling():
    """Test error handling"""
    print("Testing error handling...")
    cmd = f"python json_diff_cli.py nonexistent.json test_data/example1.json"
    returncode, stdout, stderr = run_command(cmd)
    
    if returncode == 1:  # Error
        print("✅ Error handling test passed")
        return True
    else:
        print(f"❌ Error handling test failed: returncode={returncode}, stderr={stderr}")
        return False

def test_stdin():
    """Test stdin input"""
    print("Testing stdin input...")
    cmd = f'echo \'{{"test": "value"}}\' | python json_diff_cli.py - test_data/example1.json'
    returncode, stdout, stderr = run_command(cmd)
    
    if returncode == 2:  # Different
        print("✅ Stdin test passed")
        return True
    else:
        print(f"❌ Stdin test failed: returncode={returncode}, stderr={stderr}")
        return False

def main():
    """Run all tests"""
    print("Running JSON Diff CLI tests...\n")
    
    os.chdir(os.path.dirname(__file__))
    
    tests = [
        test_basic_diff,
        test_summary_format,
        test_identical_files,
        test_error_handling,
        test_stdin
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed!")
        return 0
    else:
        print("❌ Some tests failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())