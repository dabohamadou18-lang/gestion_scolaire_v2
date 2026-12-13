from django.shortcuts import redirect


class PrivateAccessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        allowed_prefixes = [
            '/private-access/',
            '/static/',
            '/admin/login/',
            '/login/',
            '/logout/',
        ]

        allowed_exact_paths = [
            '/favicon.ico',
        ]

        if request.path in allowed_exact_paths or any(request.path.startswith(prefix) for prefix in allowed_prefixes):
            return self.get_response(request)

        if request.user.is_authenticated and request.user.is_superuser:
            return self.get_response(request)

        if request.session.get('private_access_granted') is True:
            return self.get_response(request)

        return redirect('/private-access/')


class NoIndexMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        response["X-Robots-Tag"] = "noindex, nofollow, noarchive, nosnippet"
        return response
