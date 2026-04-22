
from django.shortcuts import render, get_object_or_404, redirect

from .forms import CourseForms
from .models import Course, Teacher, Student, Group


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {'courses': courses})


def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    groups = course.groups.all()
    students = course.students.all()
    context={
        'course': course,
        'groups': groups,
        'students': students
    }
    return render(request, 'course_detail.html', context)


def course_create(request):
    if request.method=='POST':
        form=CourseForms(request.POST)
        if form.is_valid():
            form.save()
            return redirect("course_list.html")
    else:
        form=CourseForms()
    return render(request,"course_create.html",{'form':form})



def teacher_list(request):
    teachers = Teacher.objects.all()
    context={
        'teachers': teachers
    }
    return render(request, 'teacher_list.html', context)


def teacher_detail(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)
    groups = teacher.groups.all()
    context = {
        'teacher': teacher,
        'groups': groups
    }

    return render(request, 'teacher_detail.html', context)


def student_list(request):
    students = Student.objects.all()
    context = {
        'students': students
    }
    return render(request, 'student_list.html', context)


def student_detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    courses = student.courses.all()
    groups = student.groups.all()
    context = {
        'student': student,
        'courses': courses,
        'groups': groups
    }

    return render(request, 'student_detail.html', context)


def group_list(request):
    groups = Group.objects.select_related('course', 'teacher').all()
    context = {
        'groups': groups
    }
    return render(request, 'group_list.html', context)


def group_detail(request, group_id):
    group = get_object_or_404(Group, id=group_id)
    students = group.students.all()
    context = {
        'group': group,
        'students': students
    }

    return render(request, 'group_detail.html', context)






