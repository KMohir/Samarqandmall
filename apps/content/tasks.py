from celery import shared_task
from django.core.management import call_command


@shared_task
def fetch_cinema_data():
    """
    Celery задача для периодического получения данных из API кинотеатра
    Запускается по расписанию через Celery Beat (каждый час)
    """
    call_command('fetch_cinema_data')
    return 'Cinema data fetched successfully'

