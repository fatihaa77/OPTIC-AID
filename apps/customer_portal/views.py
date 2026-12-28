import torch
from django.http import HttpResponse
from torchvision import transforms
from PIL import Image
from django.contrib import messages
from django.shortcuts import redirect, render
from apps.authentication.models import User
from apps.customer_portal.utils.helpers import get_model
from apps.customer_portal.models import Records, Appointment
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from weasyprint import HTML
import tempfile
from apps.website.models import DiseaseCausesAndTreatment


@login_required(login_url='authentication:login')
def dashboard(request):
    initials = ''.join([name[0].upper() for name in request.user.first_name.split()])
    doctors = User.objects.filter(role='Doctor', availability="available")
    records = Records.objects.filter(user=request.user)
    appointments = Appointment.objects.filter(user=request.user)
    return render(request, 'Dashboard.html', context={'initials': initials, "doctors": doctors,
                                                      "records": records, "appointments": appointments})


@login_required(login_url='authentication:login')
def detect(request):
    if request.method == "POST":
        # Extract data from the detect form
        eye_type = request.POST.get("eye_type")
        image_file = request.FILES.get("image_file")

        if image_file:
            # Open the uploaded image
            img = Image.open(image_file)

            # Define the transformation for the image
            transform = transforms.Compose([
                transforms.Resize(256),
                transforms.CenterCrop(224),
                transforms.ToTensor(),
                transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
            ])

            # Apply the transformation to the image
            img_tensor = transform(img).unsqueeze(0)  # Add batch dimension

            model, class_labels = get_model(eye_type)

            # Make a prediction with the model
            with torch.no_grad():
                output = model(img_tensor)

            # Get the predicted class (this is just a placeholder, adjust based on your model)
            _, predicted_class = torch.max(output, 1)

            # Example of mapping class indices to labels (you'll need to modify this based on your model's classes)
            predicted_label = class_labels[predicted_class.item()]

            # Print or log the prediction
            print(f"Predicted Class: {predicted_label}")

            record = Records.objects.create(
                user=request.user,
                eye_type=eye_type.title(),
                eye_image=image_file,
                prediction=predicted_label,
            )
            record.save()

            # Send a success message with prediction
            messages.success(request, f"Detected: {predicted_label.replace('_', ' ').title()}")
        else:
            messages.error(request, "No image uploaded.")

        return redirect('customer_portal:customer_dashboard')


@login_required(login_url='authentication:login')
def appointment(request):
    if request.method == "POST":
        # Extract data from the detect form
        datetime = request.POST.get("datetime")
        doctor = User.objects.get(id=request.POST.get("doctors"))
        record = Records.objects.get(id=request.POST.get("records"))
        appointment = Appointment.objects.create(
            user=request.user,
            doctor=doctor,
            record=record,
            datetime=datetime
        )
        appointment.save()
        messages.success(request, "Appointment Created")
    return redirect('customer_portal:customer_dashboard')


@login_required(login_url='authentication:login')
def generate_report(request, pk):
    record = Records.objects.get(id=pk)
    disease_tre_medication = DiseaseCausesAndTreatment.objects.filter(name=record.prediction).first()

    if disease_tre_medication:
        report_data = {
            "patient_name": record.user.first_name.title(),
            "patient_email": record.user.email,
            "report_date": f"{timezone.now().strftime('%d/%m/%Y')} (DD/MM/YYYY)",
            "disease_name": disease_tre_medication.name.title(),
            "disease_category": disease_tre_medication.category.title(),
            "causes": disease_tre_medication.causes,
            "treatments": disease_tre_medication.treatments,
            "medications": disease_tre_medication.medications,
        }
        html_string = render(request, 'report.html', context=report_data).content

        with tempfile.NamedTemporaryFile(delete=False) as output:
            HTML(string=html_string).write_pdf(target=output.name)
            output.seek(0)
            response = HttpResponse(output.read(), content_type='application/pdf')
            response['Content-Disposition'] = 'attachment; filename="medical_report.pdf"'

        messages.success(request, "Report Downloaded Successfully")
        return response
    else:
        messages.error(request, "No Report Available")
        if request.user.role == 'Doctor':
            return redirect('doctor_portal:doctor_dashboard')
        return redirect('customer_portal:customer_dashboard')