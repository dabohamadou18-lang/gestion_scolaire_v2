from django.conf import settings
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_protect
from django.contrib.auth import logout


@csrf_protect
def private_access_view(request):
    error = None

    if request.method == 'POST':
        password = request.POST.get('password', '').strip()

        if password == settings.GLOBAL_ACCESS_PASSWORD:
            request.session['private_access_granted'] = True
            return redirect('/')
        else:
            error = "Mot de passe incorrect."

    return render(request, 'security/private_access.html', {'error': error})
def full_logout(request):
    logout(request)
    request.session.pop("private_access_granted", None)
    return redirect("/private-access/")