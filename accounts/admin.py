from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import StudentProfile, InstructorProfile, Course, Progress

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user',)
    search_fields = ('user__username',)

@admin.register(InstructorProfile)
class InstructorProfileAdmin(admin.ModelAdmin):
    list_display = ('user',)
    search_fields = ('user__username',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)

@admin.register(Progress)
class ProgressAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'completed_lessons', 'last_accessed')
    list_filter = ('course',)
    search_fields = ('student__user__username', 'course__title')
