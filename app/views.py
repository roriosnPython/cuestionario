from django.shortcuts import render, redirect
from django.conf import settings
from django.core.mail import EmailMultiAlternatives


def home(request):
    return render(request, 'app/index.html')


def cuestionario(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre", "").strip()
        apellido = request.POST.get("apellido", "").strip()
        edad = request.POST.get("edad", "").strip()
        contacto = request.POST.get("contacto", "").strip()
        email = request.POST.get("email", "").strip()
        instagram = request.POST.get("instagram", "").strip()
        ciudad = request.POST.get("ciudad", "").strip()
        objetivo = request.POST.get("objetivo", "").strip()
        trabajo = request.POST.get("trabajo", "").strip()
        inversion = request.POST.get("inversion", "").strip()

        # 📋 cuerpo HTML ordenado
        html = f"""
        <div style="font-family:Arial,Helvetica,sans-serif;line-height:1.5">
          <h2>📋 Nuevo cuestionario recibido</h2>
          <table style="border-collapse:collapse;width:100%;max-width:680px">
            <tbody>
              <tr><td><strong>1. Nombre</strong></td><td>{nombre}</td></tr>
              <tr><td><strong>2. Apellido</strong></td><td>{apellido}</td></tr>
              <tr><td><strong>3. Rango de edad</strong></td><td>{edad}</td></tr>
              <tr><td><strong>4. Nº contacto</strong></td><td>{contacto}</td></tr>
              <tr><td><strong>5. Email</strong></td><td>{email}</td></tr>
              <tr><td><strong>6. Instagram</strong></td><td>{instagram}</td></tr>
              <tr><td><strong>7. Ciudad</strong></td><td>{ciudad}</td></tr>
              <tr><td><strong>8. Objetivo (120 días)</strong></td><td>{objetivo}</td></tr>
              <tr><td><strong>9. Trabajo / Rol</strong></td><td>{trabajo}</td></tr>
              <tr><td><strong>10. Inversión dispuesta</strong></td><td>{inversion}</td></tr>
            </tbody>
          </table>
        </div>
        """

        msg = EmailMultiAlternatives(
            subject="Nuevo cuestionario completado 🚀",
            body="Nuevo cuestionario recibido (ver versión HTML).",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=["correosdylanformulario@gmail.com"],  # 👈 cambia a tu correo
            reply_to=[email] if email else None,
        )
        msg.attach_alternative(html, "text/html")
        msg.send()

        return redirect("gracias")

    return render(request, "app/index.html")   # 👈 importante: app/index.html


def gracias(request):
    return render(request, "app/gracias.html")  # 👈 importante: app/gracias.html
