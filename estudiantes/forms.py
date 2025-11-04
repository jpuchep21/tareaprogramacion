# estudiantes/forms.py

from django import forms
from .models import Estudiante

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'edad', 'correo'] # Campos del modelo a usar

    
    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')
        if any(char.isdigit() for char in nombre):
            # Si se cumple la condición, se lanza un error de validación
            raise forms.ValidationError("El nombre no puede contener números.")
        return nombre

    
    def clean_edad(self):
        edad = self.cleaned_data.get('edad')
        
        # Esta validación es la que tú añadiste, está perfecta.
        if edad < 0:
            raise forms.ValidationError("La edad no puede ser un número negativo.")
        
        # Esta es la validación original del PDF
        if edad < 5: 
            raise forms.ValidationError("La edad debe ser mayor o igual a 5 años.")
            
        return edad