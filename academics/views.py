from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from .models import Classe, Matiere, Enseignant, Parent, Eleve, Note, Absence, Bulletin
from .forms import ClasseForm, MatiereForm, EnseignantForm, ParentForm, EleveForm, NoteForm, AbsenceForm, BulletinForm
from .models import TableauHonneur
from users.decorators import roles_required

def paginate(request, queryset, per_page=10):
    paginator = Paginator(queryset, per_page)
    page_number = request.GET.get("page")
    return paginator.get_page(page_number)

@login_required
def accueil_academics(request):
    return redirect("dashboard")

@roles_required(["admin", "enseignant"])
def liste_classes(request):
    q = request.GET.get("q", "")
    data = Classe.objects.filter(nom__icontains=q).order_by("niveau", "nom")
    return render(request, "academics/liste.html", {"titre": "Classes", "items": paginate(request, data), "q": q, "add_url": "ajouter_classe", "edit_url": "modifier_classe", "delete_url": "supprimer_classe"})

@roles_required(["admin"])
def ajouter_classe(request):
    form = ClasseForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("liste_classes")
    return render(request, "academics/form.html", {"titre": "Ajouter une classe", "form": form})

@roles_required(["admin"])
def modifier_classe(request, pk):
    obj = get_object_or_404(Classe, pk=pk)
    form = ClasseForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("liste_classes")
    return render(request, "academics/form.html", {"titre": "Modifier une classe", "form": form})

@roles_required(["admin"])
def supprimer_classe(request, pk):
    obj = get_object_or_404(Classe, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("liste_classes")
    return render(request, "academics/delete.html", {"objet": obj, "retour": "liste_classes", "titre": "Supprimer une classe"})

@roles_required(["admin", "enseignant"])
def liste_matieres(request):
    q = request.GET.get("q", "")
    data = Matiere.objects.filter(nom__icontains=q).order_by("nom")
    return render(request, "academics/liste.html", {"titre": "Matières", "items": paginate(request, data), "q": q, "add_url": "ajouter_matiere", "edit_url": "modifier_matiere", "delete_url": "supprimer_matiere"})

@roles_required(["admin"])
def ajouter_matiere(request):
    form = MatiereForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("liste_matieres")
    return render(request, "academics/form.html", {"titre": "Ajouter une matière", "form": form})

@roles_required(["admin"])
def modifier_matiere(request, pk):
    obj = get_object_or_404(Matiere, pk=pk)
    form = MatiereForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("liste_matieres")
    return render(request, "academics/form.html", {"titre": "Modifier une matière", "form": form})

@roles_required(["admin"])
def supprimer_matiere(request, pk):
    obj = get_object_or_404(Matiere, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("liste_matieres")
    return render(request, "academics/delete.html", {"objet": obj, "retour": "liste_matieres", "titre": "Supprimer une matière"})

@roles_required(["admin"])
def liste_enseignants(request):
    q = request.GET.get("q", "")
    data = Enseignant.objects.filter(nom__icontains=q).order_by("nom", "prenom")
    return render(request, "academics/liste.html", {"titre": "Enseignants", "items": paginate(request, data), "q": q, "add_url": "ajouter_enseignant", "edit_url": "modifier_enseignant", "delete_url": "supprimer_enseignant"})

@roles_required(["admin"])
def ajouter_enseignant(request):
    form = EnseignantForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("liste_enseignants")
    return render(request, "academics/form.html", {"titre": "Ajouter un enseignant", "form": form})

@roles_required(["admin"])
def modifier_enseignant(request, pk):
    obj = get_object_or_404(Enseignant, pk=pk)
    form = EnseignantForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("liste_enseignants")
    return render(request, "academics/form.html", {"titre": "Modifier un enseignant", "form": form})

@roles_required(["admin"])
def supprimer_enseignant(request, pk):
    obj = get_object_or_404(Enseignant, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("liste_enseignants")
    return render(request, "academics/delete.html", {"objet": obj, "retour": "liste_enseignants", "titre": "Supprimer un enseignant"})

@roles_required(["admin"])
def liste_parents(request):
    q = request.GET.get("q", "")
    data = Parent.objects.filter(nom__icontains=q).order_by("nom", "prenom")
    return render(request, "academics/liste.html", {"titre": "Parents", "items": paginate(request, data), "q": q, "add_url": "ajouter_parent", "edit_url": "modifier_parent", "delete_url": "supprimer_parent"})

@roles_required(["admin"])
def ajouter_parent(request):
    form = ParentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("liste_parents")
    return render(request, "academics/form.html", {"titre": "Ajouter un parent", "form": form})

@roles_required(["admin"])
def modifier_parent(request, pk):
    obj = get_object_or_404(Parent, pk=pk)
    form = ParentForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("liste_parents")
    return render(request, "academics/form.html", {"titre": "Modifier un parent", "form": form})

@roles_required(["admin"])
def supprimer_parent(request, pk):
    obj = get_object_or_404(Parent, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("liste_parents")
    return render(request, "academics/delete.html", {"objet": obj, "retour": "liste_parents", "titre": "Supprimer un parent"})

@roles_required(["admin", "enseignant"])
def liste_eleves(request):
    q = request.GET.get("q", "")
    data = Eleve.objects.select_related("classe", "parent").filter(nom__icontains=q).order_by("nom", "prenom")
    return render(request, "academics/liste.html", {"titre": "Élèves", "items": paginate(request, data), "q": q, "add_url": "ajouter_eleve", "edit_url": "modifier_eleve", "delete_url": "supprimer_eleve"})

@roles_required(["admin"])
def ajouter_eleve(request):
    form = EleveForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("liste_eleves")
    return render(request, "academics/form.html", {"titre": "Ajouter un élève", "form": form})

@roles_required(["admin"])
def modifier_eleve(request, pk):
    obj = get_object_or_404(Eleve, pk=pk)
    form = EleveForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("liste_eleves")
    return render(request, "academics/form.html", {"titre": "Modifier un élève", "form": form})

@roles_required(["admin"])
def supprimer_eleve(request, pk):
    obj = get_object_or_404(Eleve, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("liste_eleves")
    return render(request, "academics/delete.html", {"objet": obj, "retour": "liste_eleves", "titre": "Supprimer un élève"})

@roles_required(["admin", "enseignant"])
def liste_notes(request):
    q = request.GET.get("q", "")
    data = Note.objects.select_related("eleve", "matiere").filter(eleve__nom__icontains=q).order_by("-date")
    return render(request, "academics/liste.html", {"titre": "Notes", "items": paginate(request, data), "q": q, "add_url": "ajouter_note", "edit_url": "modifier_note", "delete_url": "supprimer_note"})

@roles_required(["admin", "enseignant"])
def ajouter_note(request):
    form = NoteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("liste_notes")
    return render(request, "academics/form.html", {"titre": "Ajouter une note", "form": form})

@roles_required(["admin", "enseignant"])
def modifier_note(request, pk):
    obj = get_object_or_404(Note, pk=pk)
    form = NoteForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("liste_notes")
    return render(request, "academics/form.html", {"titre": "Modifier une note", "form": form})

@roles_required(["admin", "enseignant"])
def supprimer_note(request, pk):
    obj = get_object_or_404(Note, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("liste_notes")
    return render(request, "academics/delete.html", {"objet": obj, "retour": "liste_notes", "titre": "Supprimer une note"})

@roles_required(["admin", "enseignant", "parent"])
def liste_absences(request):
    q = request.GET.get("q", "")
    data = Absence.objects.select_related("eleve").filter(eleve__nom__icontains=q).order_by("-date")
    return render(request, "academics/liste.html", {"titre": "Absences", "items": paginate(request, data), "q": q, "add_url": "ajouter_absence", "edit_url": "modifier_absence", "delete_url": "supprimer_absence"})

@roles_required(["admin", "enseignant"])
def ajouter_absence(request):
    form = AbsenceForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("liste_absences")
    return render(request, "academics/form.html", {"titre": "Ajouter une absence", "form": form})

@roles_required(["admin", "enseignant"])
def modifier_absence(request, pk):
    obj = get_object_or_404(Absence, pk=pk)
    form = AbsenceForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("liste_absences")
    return render(request, "academics/form.html", {"titre": "Modifier une absence", "form": form})

@roles_required(["admin"])
def supprimer_absence(request, pk):
    obj = get_object_or_404(Absence, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("liste_absences")
    return render(request, "academics/delete.html", {"objet": obj, "retour": "liste_absences", "titre": "Supprimer une absence"})

@roles_required(["admin", "enseignant", "parent", "eleve"])
def liste_bulletins(request):
    q = request.GET.get("q", "")
    data = Bulletin.objects.select_related("eleve").filter(eleve__nom__icontains=q).order_by("eleve__nom", "trimestre")
    return render(request, "academics/liste.html", {"titre": "Bulletins", "items": paginate(request, data), "q": q, "add_url": "ajouter_bulletin", "edit_url": "modifier_bulletin", "delete_url": "supprimer_bulletin"})

@roles_required(["admin", "enseignant"])
def ajouter_bulletin(request):
    form = BulletinForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("liste_bulletins")
    return render(request, "academics/form.html", {"titre": "Ajouter un bulletin", "form": form})

@roles_required(["admin", "enseignant"])
def modifier_bulletin(request, pk):
    obj = get_object_or_404(Bulletin, pk=pk)
    form = BulletinForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("liste_bulletins")
    return render(request, "academics/form.html", {"titre": "Modifier un bulletin", "form": form})

@roles_required(["admin"])
def supprimer_bulletin(request, pk):
    obj = get_object_or_404(Bulletin, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("liste_bulletins")
    return render(request, "academics/delete.html", {"objet": obj, "retour": "liste_bulletins", "titre": "Supprimer un bulletin"})

@roles_required(["admin", "enseignant", "parent", "eleve"])
def detail_bulletin(request, pk):
    bulletin = get_object_or_404(Bulletin, pk=pk)
    notes = Note.objects.filter(eleve=bulletin.eleve, trimestre=bulletin.trimestre).select_related("matiere").order_by("matiere__nom")
    return render(request, "academics/detail_bulletin.html", {"bulletin": bulletin, "notes": notes})
@roles_required(["admin", "enseignant"])
def tableau_honneur(request):
    q = request.GET.get("q", "")
    bulletins = Bulletin.objects.filter(moyenne_generale__gte=12).select_related("eleve")
    if q:
        bulletins = bulletins.filter(eleve__nom__icontains=q)
    return render(request, "academics/tableau_d'honneur.html",{
        "bulletins": bulletins,
        "q":q,
     })

