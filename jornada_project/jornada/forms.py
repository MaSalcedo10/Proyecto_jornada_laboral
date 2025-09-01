from django import forms

class JornadaForm(forms.Form):
    hora_ingreso = forms.TimeField(label="Hora de ingreso (HH:MM)", input_formats=["%H:%M"])
    hora_salida = forms.TimeField(label="Hora de salida (HH:MM)", input_formats=["%H:%M"])