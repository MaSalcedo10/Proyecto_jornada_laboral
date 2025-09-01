from django.shortcuts import render
from .forms import JornadaForm

def convertir_a_minutos(hora):
    return hora.hour * 60 + hora.minute

def calcular_jornada(hora_ingreso, hora_salida):
    if hora_salida < hora_ingreso:
        return "Error: La hora de salida no puede ser anterior a la hora de ingreso."
    jornada = hora_salida - hora_ingreso
    horas = jornada // 60
    minutos = jornada % 60
    return f"El total de tiempo trabajado fue de: {horas} horas y {minutos} minutos."

def horas_extras(hora_ingreso, hora_salida):
    jornada_normal = 8 * 60
    total = hora_salida - hora_ingreso
    return max(0, total - jornada_normal)

def jornada_view(request):
    resultado = ""
    extras = ""
    if request.method == 'POST':
        form = JornadaForm(request.POST)
        if form.is_valid():
            ingreso = convertir_a_minutos(form.cleaned_data['hora_ingreso'])
            salida = convertir_a_minutos(form.cleaned_data['hora_salida'])

            resultado = calcular_jornada(ingreso, salida)
            extra_min = horas_extras(ingreso, salida)
            if extra_min > 0:
                horas = extra_min // 60
                minutos = extra_min % 60
                extras = f"Horas extras trabajadas: {horas} horas y {minutos} minutos."
    else:
        form = JornadaForm()

    return render(request, 'jornada/formulario.html', {
        'form': form,
        'resultado': resultado,
        'extras': extras
    })