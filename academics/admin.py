from django.contrib import admin
from .models import Classe, Matiere, Enseignant, Parent, Eleve, Note, Absence, Bulletin

admin.site.register(Classe)
admin.site.register(Matiere)
admin.site.register(Enseignant)
admin.site.register(Parent)
admin.site.register(Eleve)
admin.site.register(Note)
admin.site.register(Absence)
admin.site.register(Bulletin)
