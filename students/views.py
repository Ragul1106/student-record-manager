from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages

from .models import Student
from .forms import StudentForm
from django.shortcuts import render
from django.db.models import Count, Avg
from .models import Student

def home(request):
    total_students = Student.objects.count()
    distinct_courses = Student.objects.values('course').distinct().count()
    avg_age = Student.objects.aggregate(avg_age=Avg('age'))['avg_age'] or 0
    recent_students = Student.objects.order_by('-id')[:5]

    context = {
        'total_students': total_students,
        'distinct_courses': distinct_courses,
        'avg_age': round(avg_age, 1) if avg_age else 0,
        'recent_students': recent_students,
    }
    return render(request, 'home.html', context)

class StudentListView(ListView):
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'

class StudentDetailView(DetailView):
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'

class StudentCreateView(SuccessMessageMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('students:student-list')
    success_message = 'Student registered successfully.'

class StudentUpdateView(SuccessMessageMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('students:student-list')
    success_message = 'Student updated successfully.'

class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'students/student_confirm_delete.html'
    success_url = reverse_lazy('students:student-list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Student deleted successfully.')
        return super().delete(request, *args, **kwargs)
