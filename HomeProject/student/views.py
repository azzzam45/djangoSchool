from django.shortcuts import render
from .models import Students
# Create your views here.



def student_list(request):
    # جلب جميع الطلاب من قاعدة البيانات
    all_students = Students.objects.all()
    # إرسال البيانات إلى ملف الـ HTML
    return render(request, 'index.html', {'students': all_students})