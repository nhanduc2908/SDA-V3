# ============================================================
# RUN RMS SYSTEM - Script chạy demo
# ============================================================

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from rms_manager import RMSManager
import logging
import json


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def main():
    print("=" * 70)
    print("  RMS SYSTEM - REPORT MANAGEMENT SYSTEM v2.0")
    print("=" * 70)
    
    print("\n[1] Initializing RMS System...")
    rms = RMSManager()
    if not rms.initialize():
        print("   Failed to initialize RMS!")
        return
    
    print("   ✓ RMS System initialized successfully")
    
    print("\n[2] System Information:")
    info = rms.get_system_info()
    for key, value in info.items():
        print(f"   {key}: {value}")
    
    print("\n[3] Creating New Report...")
    report_data = {
        'name': 'Quarterly Sales Report',
        'title': 'Q1 2024 Sales Performance',
        'category': 'sales',
        'data_source': 'sales_db',
        'created_by': 'admin',
        'description': 'Quarterly sales report for Q1 2024',
        'columns': [
            {'field': 'month', 'label': 'Month', 'type': 'string'},
            {'field': 'sales', 'label': 'Sales', 'type': 'number'},
            {'field': 'profit', 'label': 'Profit', 'type': 'number'}
        ],
        'filters': {'month': ['Jan', 'Feb', 'Mar']}
    }
    
    report = rms.report_manager.create_report(report_data)
    report_id = report.get('id')
    print(f"   ✓ Report created: {report_id}")
    print(f"   Name: {report.get('name')}")
    print(f"   Category: {report.get('category')}")
    
    print("\n[4] Listing Reports:")
    reports = rms.get_reports()
    for r in reports:
        print(f"   - {r.get('name')} [{r.get('status')}] - Views: {r.get('view_count', 0)}")
    
    print("\n[5] Generating Report...")
    result = rms.generate_report(report_id)
    
    if 'error' in result:
        print(f"   ✗ Error: {result['error']}")
    else:
        print(f"   ✓ Report generated successfully")
        print(f"   Rows: {len(result.get('data', []))}")
        print(f"   Summary: {json.dumps(result.get('summary', {}), indent=4)}")
    
    print("\n[6] Exporting Report to PDF...")
    export = rms.export_report(report_id, 'pdf')
    
    if 'error' in export:
        print(f"   ✗ Error: {export['error']}")
    else:
        print(f"   ✓ Report exported: {export.get('filename')}")
        print(f"   Format: {export.get('format')}")
        print(f"   Size: {export.get('size', 0)} bytes")
    
    print("\n[7] System Statistics:")
    stats = rms.get_statistics()
    for key, value in stats.items():
        print(f"   {key}: {value}")
    
    print("\n[8] Health Check:")
    health = rms.health_check()
    print(f"   Status: {health.get('status')}")
    for component, status in health.get('components', {}).items():
        print(f"   {component}: {'✓' if status else '✗'}")
    
    print("\n" + "=" * 70)
    print("  RMS SYSTEM RUN COMPLETED")
    print("=" * 70)


if __name__ == "__main__":
    setup_logging()
    main()
