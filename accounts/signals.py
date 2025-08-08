from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import StudentProfile, InstructorProfile, Progress

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created and hasattr(instance, 'role'):
        if instance.role == 'student':
            StudentProfile.objects.create(user=instance)
        elif instance.role == 'instructor':
            InstructorProfile.objects.create(user=instance)

@receiver(post_delete, sender=StudentProfile)
def delete_student_progress(sender, instance, **kwargs):
    instance.progress.all().delete()
