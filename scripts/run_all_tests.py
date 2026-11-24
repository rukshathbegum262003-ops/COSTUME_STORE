import unittest
import time
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def run_suite():
    loader = unittest.TestLoader()
    suite = loader.discover('tests', pattern='test_*.py')
    
    print("=" * 70)
    print("COSTUME STORE COMPLETE SUITE EXECUTION")
    print("=" * 70)
    
    runner = unittest.TextTestRunner(verbosity=2)
    start_time = time.time()
    result = runner.run(suite)
    elapsed = time.time() - start_time
    
    print("\n" + "=" * 70)
    print(f"Ran {result.testsRun} tests in {elapsed:.3f}s")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Skipped: {len(result.skipped)}")
    print(f"Status: {'PASSED' if result.wasSuccessful() else 'FAILED'}")
    print("=" * 70)
    
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_suite()
    sys.exit(0 if success else 1)
