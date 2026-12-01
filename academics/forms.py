from django import forms
from .models import Classe, Matiere, Enseignant, Parent, Eleve, Note, Absence, Bulletin

class BaseStyledForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for _, field in self.fields.items():
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = (existing + " form-control").strip()

class ClasseForm(BaseStyledForm):
    class Meta:
        model = Classe
        fields = ["nom", "niveau"]

class MatiereForm(BaseStyledForm):
    class Meta:
        model = Matiere
        fields = ["nom", "coefficient"]

class EnseignantForm(BaseStyledForm):
    class Meta:
        model = Enseignant
        fields = ["nom", "prenom", "telephone", "email", "matieres"]

class ParentForm(BaseStyledForm):
    class Meta:
        model = Parent
        fields = ["nom", "prenom", "telephone", "email", "adresse"]

class EleveForm(BaseStyledForm):
    class Meta:
        model = Eleve
        fields = ["nom", "prenom", "date_naissance", "classe", "parent"]
        widgets = {"date_naissance": forms.DateInput(attrs={"type": "date"})}

class NoteForm(BaseStyledForm):
    class Meta:
        model = Note
        fields = ["eleve", "matiere", "valeur", "trimestre"]

    def clean_valeur(self):
        valeur = self.cleaned_data["valeur"]
        if valeur < 0 or valeur > 20:
            raise forms.ValidationError("La note doit être comprise entre 0 et 20.")
        return valeur

class AbsenceForm(BaseStyledForm):
    class Meta:
        model = Absence
        fields = ["eleve", "date", "motif", "justifiee"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}

class BulletinForm(BaseStyledForm):
    class Meta:
        model = Bulletin
        fields = ["eleve", "trimestre"]
