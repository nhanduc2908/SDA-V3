\"\"\"
TEST RMS SYSTEM
\"\"\"

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rms_manager import RMSManager
import logging


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def test_rms():
    print("=" * 60)
    print("TESTING RMS SYSTEM")
    print("=" * 60)
    
    print("\n1. Initializing RMS Manager...")
    rms = RMSManager()
    success = rms.initialize()
    print(f"   Result: {'SUCCESS' if success else 'FAILED'}")
    
    if not success:
        print("   Failed to initialize RMS")
        return
    
    print("\n2. Health Check...")
    health = rms.health_check()
    for component, status in health['components'].items():
        print(f"   {component}: {'✓' if status else '✗'}")
    
    print("\n3. System Statistics...")
    stats = rms.get_statistics()
    for key, value in stats.items():
        print(f"   {key}: {value}")
    
    print("\n4. Listing Reports...")
    reports = rms.get_reports()
    for report in reports:
        print(f"   - {report.get('name')} ({report.get('category')})")
    
    if reports:
        print("\n5. Generating Report...")
        report_id = reports[0].get('id')
        result = rms.generate_report(report_id)
        if 'error' in result:
            print(f"   Error: {result['error']}")
        else:
            print(f"   Report generated with {len(result.get('data', []))} rows")
            print(f"   Summary: {result.get('summary', {})}")
    
    print("\n" + "=" * 60)
    print("TEST COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    setup_logging()
    test_rms()
