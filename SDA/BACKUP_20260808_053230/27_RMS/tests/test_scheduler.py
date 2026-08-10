\"\"\"
TEST SCHEDULER SYSTEM
\"\"\"

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scheduler.services.scheduler_manager import SchedulerManager
import logging
from datetime import datetime, timedelta


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def test_scheduler():
    print("=" * 60)
    print("TESTING SCHEDULER SYSTEM")
    print("=" * 60)
    
    print("\n1. Initializing Scheduler Manager...")
    scheduler = SchedulerManager()
    success = scheduler.initialize()
    print(f"   Result: {'SUCCESS' if success else 'FAILED'}")
    
    if not success:
        return
    
    print("\n2. Creating Job...")
    job_data = {
        'name': 'Test Report Job',
        'description': 'Generate test report every hour',
        'group': 'report',
        'job_type': 'report',
        'schedule_type': 'interval',
        'interval_seconds': 3600,
        'parameters': {'report_id': 'test_report'},
        'priority': 'normal',
        'created_by': 'admin'
    }
    
    job = scheduler.create_job(job_data)
    job_id = job.get('id')
    print(f"   Job created: {job_id}")
    print(f"   Name: {job.get('name')}")
    print(f"   Type: {job.get('job_type')}")
    
    print("\n3. Getting Job...")
    retrieved = scheduler.get_job(job_id)
    print(f"   Job found: {retrieved.get('name')}")
    print(f"   Group: {retrieved.get('group')}")
    
    print("\n4. Getting All Jobs...")
    jobs = scheduler.get_all_jobs()
    print(f"   Total jobs: {len(jobs)}")
    
    print("\n5. Executing Job...")
    instance = scheduler.execute_job(job_id, 'user', {'report_id': 'test'})
    instance_id = instance.get('id')
    print(f"   Instance created: {instance_id}")
    print(f"   Status: {instance.get('status')}")
    
    print("\n6. Getting Instance...")
    instance_retrieved = scheduler.get_instance(instance_id)
    print(f"   Instance status: {instance_retrieved.get('status')}")
    
    print("\n7. Getting Instances...")
    instances = scheduler.get_instances(job_id)
    print(f"   Total instances: {len(instances)}")
    
    print("\n8. Getting Statistics...")
    stats = scheduler.get_statistics()
    for key, value in stats.items():
        print(f"   {key}: {value}")
    
    print("\n9. Searching Jobs...")
    search_results = scheduler.search_jobs('report')
    print(f"   Found {len(search_results)} jobs matching 'report'")
    
    print("\n10. Getting Next Run Time...")
    next_run = scheduler.get_next_run_time(job_id)
    print(f"   Next run: {next_run}")
    
    print("\n11. Pausing Job...")
    paused = scheduler.pause_job(job_id)
    print(f"   Job paused: {paused}")
    
    job_paused = scheduler.get_job(job_id)
    print(f"   Job active: {job_paused.get('is_active')}")
    
    print("\n12. Resuming Job...")
    resumed = scheduler.resume_job(job_id)
    print(f"   Job resumed: {resumed}")
    
    print("\n" + "=" * 60)
    print("TEST SCHEDULER COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    setup_logging()
    test_scheduler()
