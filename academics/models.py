from django.db import models

class Classe(models.Model):
    nom = models.CharField(max_length=50)
    niveau = models.CharField(max_length=50)
    def __str__(self):
        return f"{self.nom} ({self.niveau})"

class Matiere(models.Model):
    nom = models.CharField(max_length=100)
    coefficient = models.PositiveIntegerField(default=1)
    def __str__(self):
        return self.nom

class Enseignant(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    matieres = models.ManyToManyField(Matiere, blank=True)
    def __str__(self):
        return f"{self.prenom} {self.nom}"

class Parent(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    adresse = models.CharField(max_length=255, blank=True)
    def __str__(self):
        return f"{self.prenom} {self.nom}"

class Eleve(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField(null=True, blank=True)
    classe = models.ForeignKey(Classe, on_delete=models.SET_NULL, null=True, blank=True)
    parent = models.ForeignKey(Parent, on_delete=models.SET_NULL, null=True, blank=True)
    def __str__(self):
        return f"{self.prenom} {self.nom}"

class Note(models.Model):
    eleve = models.ForeignKey(Eleve, on_delete=models.CASCADE)
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE)
    valeur = models.FloatField()
    trimestre = models.CharField(max_length=2, choices=[("T1", "T1"), ("T2", "T2"), ("T3", "T3")], default="T1")
    date = models.DateField(auto_now_add=True)
    def __str__(self):
        return f"{self.eleve} - {self.matiere} - {self.valeur}"

class Absence(models.Model):
    eleve = models.ForeignKey(Eleve, on_delete=models.CASCADE)
    date = models.DateField()
    motif = models.CharField(max_length=255, blank=True)
    justifiee = models.BooleanField(default=False)
    def __str__(self):
        return f"{self.eleve} - {self.date}"

class TableauHonneur(models.Model):
    eleve = models.ForeignKey(Eleve, on_delete=models.CASCADE,related_name="tableau_honneur")
    moyenne = models.DecimalField(max_digits=5, decimal_places=2)
    annee_scolaire = models.CharField(max_length=50)
    date_attribution = models.DateField(auto_now_add=True)
    remarque = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.eleve} - {self.annee_scolaire}"

class Bulletin(models.Model):
    TRIMESTRES = [("T1", "Trimestre 1"), ("T2", "Trimestre 2"), ("T3", "Trimestre 3")]
    eleve = models.ForeignKey(Eleve, on_delete=models.CASCADE)
    trimestre = models.CharField(max_length=2, choices=TRIMESTRES)
    moyenne_generale = models.FloatField(default=0)
    appreciation = models.CharField(max_length=255, blank=True)

    def calculer_moyenne(self):
        notes = Note.objects.filter(eleve=self.eleve, trimestre=self.trimestre).select_related("matiere")
        if not notes.exists():
            return 0
        total = 0
        coef_total = 0
        for note in notes:
            coef = note.matiere.coefficient or 1
            total += note.valeur * coef
            coef_total += coef
        return round(total / coef_total, 2) if coef_total else 0

    def generer_appreciation(self):
        m = self.moyenne_generale
        if m >= 16:
            return "Excellent"
        if m >= 14:
            return "Très bien"
        if m >= 12:
            return "Bien"
        if m >= 10:
            return "Passable"
        return "Insuffisant"

    def save(self, *args, **kwargs):
        self.moyenne_generale = self.calculer_moyenne()
        self.appreciation = self.generer_appreciation()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.eleve} - {self.get_trimestre_display()} - {self.moyenne_generale}"
