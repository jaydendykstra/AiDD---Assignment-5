"""
Test runner script for the Flask website.
This script runs all test files and provides a summary of results.
"""

import pytest
import sys
import os

def run_all_tests():
    """Run all test files in the project."""
    print("🧪 Running Flask Website Tests...")
    print("=" * 50)
    
    # List of test files
    test_files = [
        'test_database.py',
        'test_projects.py'
    ]
    
    # Check if test files exist
    missing_files = []
    for test_file in test_files:
        if not os.path.exists(test_file):
            missing_files.append(test_file)
    
    if missing_files:
        print(f"❌ Missing test files: {', '.join(missing_files)}")
        return False
    
    # Run pytest with verbose output
    try:
        result = pytest.main([
            '-v',  # Verbose output
            '--tb=short',  # Short traceback format
            '--color=yes',  # Colored output
            *test_files
        ])
        
        if result == 0:
            print("\n✅ All tests passed!")
            return True
        else:
            print(f"\n❌ Some tests failed (exit code: {result})")
            return False
            
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
