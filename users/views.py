from selectors import SelectSelector

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from academics.models import Classe, Eleve, Enseignant, Matiere, Note, Absence, Bulletin, Parent

def home(request):
    return redirect("dashboard" if request.user.is_authenticated else "login")

@login_required
def dashboard(request):
    ctx = {
        "nb_classes": Classe.objects.count(),
        "nb_eleves": Eleve.objects.count(),
        "nb_enseignants": Enseignant.objects.count(),
        "nb_parents": Parent.objects.count(),
        "nb_matieres": Matiere.objects.count(),
        "nb_notes": Note.objects.count(),
        "nb_absences": Absence.objects.count(),
        "nb_bulletins": Bulletin.objects.count(),
        "nb_tableau_honneur": Bulletin.objects.filter(moyenne_generale__gte=12).count(),
    }
    print("USER =", request.user.username)
    print("ROLE =", request.user.role)
    if request.user.role == "enseignant":
        return render(request, "users/dashboard_enseignant.html", ctx)
    elif request.user.role == "parent":
        return render(request, "users/dashboard_parent.html", ctx)
    elif request.user.role == "eleve":
        return render(request, "users/dashboard_eleve.html", ctx)
    elif request.user.role == "admin":
        return render(request, "users/dashboard_admin.html", ctx)
    else:
        return redirect("login")

