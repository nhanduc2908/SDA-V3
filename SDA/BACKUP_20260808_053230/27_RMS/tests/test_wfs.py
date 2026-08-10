\"\"\"
TEST WFS SYSTEM
\"\"\"

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from wfs.services.workflow_manager import WorkflowManager
from utils.rms_with_wfs import RMSWithWFS
import logging


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def test_wfs():
    print("=" * 60)
    print("TESTING WFS SYSTEM")
    print("=" * 60)
    
    print("\n1. Initializing Workflow Manager...")
    wfs = WorkflowManager()
    success = wfs.initialize()
    print(f"   Result: {'SUCCESS' if success else 'FAILED'}")
    
    if not success:
        return
    
    print("\n2. Listing Workflow Definitions...")
    definitions = wfs.get_definitions()
    for d in definitions:
        print(f"   - {d.get('name')} ({d.get('category')})")
    
    print("\n3. Starting New Workflow...")
    context = {
        'report_id': 'RPT001',
        'report_name': 'Monthly Sales Report',
        'created_by': 'admin'
    }
    
    instance = wfs.start_workflow(definitions[0]['id'], context, 'admin')
    print(f"   Workflow started: {instance.get('id')}")
    print(f"   Status: {instance.get('status')}")
    print(f"   Current Step: {instance.get('current_step')}")
    
    print("\n4. Getting Tasks...")
    tasks = wfs.get_tasks(instance['id'])
    for task in tasks:
        print(f"   - {task.get('title')} [{task.get('status')}]")
    
    print("\n5. Completing Tasks...")
    if tasks:
        for task in tasks:
            result = wfs.complete_task(task['id'], 'complete', 'Task completed')
            print(f"   Task {task['id']}: {result.get('status')}")
    
    print("\n6. Getting Updated Instance...")
    updated = wfs.get_instance(instance['id'])
    print(f"   Status: {updated.get('status')}")
    print(f"   Progress: {updated.get('progress')}%")
    
    print("\n7. Getting Statistics...")
    stats = wfs.get_statistics()
    for key, value in stats.items():
        print(f"   {key}: {value}")
    
    print("\n" + "=" * 60)
    print("TEST WFS COMPLETED")
    print("=" * 60)


def test_rms_with_wfs():
    print("=" * 60)
    print("TESTING RMS WITH WFS")
    print("=" * 60)
    
    print("\n1. Initializing RMS with WFS...")
    rms_wfs = RMSWithWFS()
    success = rms_wfs.initialize()
    print(f"   Result: {'SUCCESS' if success else 'FAILED'}")
    
    if not success:
        return
    
    print("\n2. Creating Report with Workflow...")
    report_data = {
        'name': 'Quarterly Report',
        'title': 'Q1 2024 Performance Report',
        'category': 'sales',
        'data_source': 'sales_db',
        'created_by': 'admin'
    }
    
    result = rms_wfs.create_report_with_workflow(report_data)
    print(f"   Report created: {result['report'].get('id')}")
    print(f"   Workflow started: {result['workflow'].get('id')}")
    
    print("\n3. Getting Report Status...")
    status = rms_wfs.get_report_status(result['report']['id'])
    print(f"   Report: {status['report'].get('name')}")
    print(f"   Workflow Status: {status['workflow'].get('status') if status['workflow'] else 'N/A'}")
    
    print("\n4. Getting Statistics...")
    stats = rms_wfs.get_all_stats()
    print(f"   RMS Reports: {stats['rms'].get('total_reports')}")
    print(f"   WFS Instances: {stats['wfs'].get('total_instances')}")
    
    print("\n" + "=" * 60)
    print("TEST RMS WITH WFS COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    setup_logging()
    test_wfs()
    print("\n")
    test_rms_with_wfs()
