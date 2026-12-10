from django.shortcuts import render

# Create your views here.
from django.views.generic import TemplateView

from .models import Education, Experience, Language, Profile, Project, SkillCategory


class CVView(TemplateView):
    template_name = "cv/cv.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            profile=Profile.objects.prefetch_related("social_links").first(),
            experiences=Experience.objects.filter(is_visible=True).prefetch_related("points"),
            education=Education.objects.filter(is_visible=True),
            skill_categories=SkillCategory.objects.prefetch_related("skills").filter(skills__isnull=False).distinct(),
            languages=Language.objects.all(),
            projects=Project.objects.filter(is_visible=True).prefetch_related("technologies", "media"),
        )
        return context