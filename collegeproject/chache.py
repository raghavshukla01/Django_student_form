from django.core.cache import cache
from django.http import HttpResponse

def home(request):
    data = cache.get('my_key')

    if data is None:
        time.sleep(2)
        data = "Hello World"
        cache.set('my_key', data, timeout=10)

    return HttpResponse(data)