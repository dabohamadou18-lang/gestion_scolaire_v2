from functools import wraps
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

def roles_required(roles):
    def decorator(view_func):
        @login_required
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if request.user.role in roles:
                return view_func(request, *args, **kwargs)
            return HttpResponseForbidden("Accès refusé.")
        return wrapper
    return decorator
