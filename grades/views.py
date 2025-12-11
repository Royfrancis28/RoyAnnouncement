from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Dummy grades
dummy_grades = [
    {'subject': {'code': 'ISE101', 'name': 'Free Electives 1'}, 'semester': '1st', 'grade': 88},
    {'subject': {'code': 'ISE102', 'name': 'Free Electives 2 '}, 'semester': '1st', 'grade': 92},
    {'subject': {'code': 'CC106', 'name': 'Application Dev '}, 'semester': '1st', 'grade': 75},
    {'subject': {'code': 'IS106', 'name': ' Is Project'}, 'semester': '1st', 'grade': 82},
    {'subject': {'code': 'IS205', 'name': ' Quantitative Method'}, 'semester': '1st', 'grade': 97},
]


@login_required
def grades_view(request):
    return render(request, 'grades/grades.html', {'grades': dummy_grades})

@login_required
def grades_pdf(request):
    # Placeholder for PDF generation
    return render(request, 'grades/grades.html', {'grades': dummy_grades})
