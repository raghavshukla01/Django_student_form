import time

def simple_timing_middleware(get_response):
    print("Middleware initialized")

    def middleware(request):
        start_time = time.time()

        response = get_response(request)

        elapsed = (time.time() - start_time) * 1000
        response["X-Response-Time-ms"] = str(elapsed)
        print(f"Response time: {elapsed} ms")

        return response

    return middleware

