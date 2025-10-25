from django.shortcuts import render
from django.http import HttpResponse
from django.utils.html import escape
from .forms import ResumeForm
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph

def resume_view(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST)
        if form.is_valid():
            # --- IMPROVEMENT: ESCAPE ALL CLEANED DATA BEFORE USE ---
            cd = {key: escape(str(value)) for key, value in form.cleaned_data.items()}

            response = HttpResponse(content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="resume_{cd["last_name"]}.pdf"'

            p = canvas.Canvas(response, pagesize=letter)
            width, height = letter

            header_color = (0.0, 0.5, 0.8)
            text_color = (0.2, 0.2, 0.2)
            section_color = (0.0, 0.6, 0.5)

            # HEADER
            p.setFillColorRGB(*header_color)
            p.rect(0, height - 1.2 * inch, width, 1.2 * inch, fill=1, stroke=0)
            p.setFillColorRGB(1, 1, 1)
            p.setFont("Helvetica-Bold", 24)
            full_name = f"{cd['first_name']} {cd['middle_name']} {cd['last_name']}".replace("  ", " ")
            p.drawCentredString(width / 2.0, height - 0.75 * inch, full_name)

            # CONTACT INFO
            p.setFont("Helvetica", 10)
            contact_info = f"Email: {cd['email']} | Phone: {cd['phone']}"
            p.drawCentredString(width / 2.0, height - 1.0 * inch, contact_info)

            # MAIN CONTENT
            y_position = height - 2 * inch
            styles = getSampleStyleSheet()
            styleN = styles['Normal']
            styleN.textColor = text_color

            def draw_section(title, content_text):
                nonlocal y_position
                p.setFillColorRGB(*section_color)
                p.setFont("Helvetica-Bold", 16)
                p.drawString(1 * inch, y_position, title)
                p.line(1 * inch, y_position - 0.1 * inch, width - 1 * inch, y_position - 0.1 * inch)
                y_position -= 0.4 * inch

                p.setFillColorRGB(*text_color)
                # REPLACE ESCAPED NEWLINES WITH <BR/> FOR PDF RENDERING
                content_paragraph = Paragraph(content_text.replace('\n', '<br/>'), styleN)
                content_paragraph.wrapOn(p, width - 2.2 * inch, height)
                p_height = content_paragraph.height
                content_paragraph.drawOn(p, 1.1 * inch, y_position - p_height)
                y_position -= (p_height + 0.5 * inch)

            # EDUCATION SECTION
            p.setFillColorRGB(*section_color)
            p.setFont("Helvetica-Bold", 16)
            p.drawString(1 * inch, y_position, "Education")
            p.line(1 * inch, y_position - 0.1 * inch, width - 1 * inch, y_position - 0.1 * inch)
            y_position -= 0.4 * inch

            p.setFillColorRGB(*text_color)
            p.setFont("Helvetica-Bold", 12)
            p.drawString(1.1 * inch, y_position, cd['university'])
            p.setFont("Helvetica-Oblique", 10)
            p.drawRightString(width - 1.1 * inch, y_position, f"Graduated: {cd['graduation_year']}")
            y_position -= 0.25 * inch
            p.setFont("Helvetica", 11)
            p.drawString(1.1 * inch, y_position, f"Degree: {cd['degree']}")
            y_position -= 0.5 * inch

            draw_section("Work Experience", cd['experience'])
            draw_section("Skills", cd['skills'])

            p.showPage()
            p.save()
            return response
    else:
        form = ResumeForm()
    return render(request, 'generator/resume.html', {'form': form})

def about_view(request):
    return render(request, 'generator/about.html')
