\"\"\"
DATE UTILS - Xu ly ngay gio
\"\"\"

from datetime import datetime, timedelta, date
from typing import Optional
import time, calendar

class DateUtils:
    DATE_FORMAT = "%Y-%m-%d"
    DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"
    TIME_FORMAT = "%H:%M:%S"
    
    @staticmethod
    def now() -> datetime:
        return datetime.now()
    
    @staticmethod
    def today() -> date:
        return date.today()
    
    @staticmethod
    def to_datetime(date_str: str, format: str = None) -> Optional[datetime]:
        if not date_str: return None
        if format is None: format = DateUtils.DATETIME_FORMAT
        try: return datetime.strptime(date_str, format)
        except ValueError: return None
    
    @staticmethod
    def to_string(dt: datetime, format: str = None) -> str:
        if not dt: return ""
        if format is None: format = DateUtils.DATETIME_FORMAT
        return dt.strftime(format)
    
    @staticmethod
    def to_date_string(dt: datetime) -> str:
        return dt.strftime(DateUtils.DATE_FORMAT)
    
    @staticmethod
    def to_time_string(dt: datetime) -> str:
        return dt.strftime(DateUtils.TIME_FORMAT)
    
    @staticmethod
    def get_timestamp() -> int:
        return int(time.time())
    
    @staticmethod
    def from_timestamp(timestamp: int) -> datetime:
        return datetime.fromtimestamp(timestamp)
    
    @staticmethod
    def add_days(dt: datetime, days: int) -> datetime:
        return dt + timedelta(days=days)
    
    @staticmethod
    def add_hours(dt: datetime, hours: int) -> datetime:
        return dt + timedelta(hours=hours)
    
    @staticmethod
    def add_minutes(dt: datetime, minutes: int) -> datetime:
        return dt + timedelta(minutes=minutes)
    
    @staticmethod
    def difference(start: datetime, end: datetime) -> timedelta:
        return end - start
    
    @staticmethod
    def is_expired(dt: datetime, threshold_minutes: int = 0) -> bool:
        if not dt: return True
        now = DateUtils.now()
        if threshold_minutes > 0:
            return dt + timedelta(minutes=threshold_minutes) < now
        return dt < now
    
    @staticmethod
    def get_age(birth_date: date) -> int:
        today = date.today()
        return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    
    @staticmethod
    def get_days_in_month(year: int, month: int) -> int:
        return calendar.monthrange(year, month)[1]
    
    @staticmethod
    def is_leap_year(year: int) -> bool:
        return calendar.isleap(year)
    
    @staticmethod
    def get_week_number(dt: datetime) -> int:
        return dt.isocalendar()[1]
    
    @staticmethod
    def get_day_of_week(dt: datetime) -> str:
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        return days[dt.weekday()]
