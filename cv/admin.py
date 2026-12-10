from django.contrib import admin
from modeltranslation.admin import TabbedTranslationAdmin, TranslationStackedInline, TranslationTabularInline
from .models import Education, Experience, ExperiencePoint, Language, Profile, SocialLink, Project, ProjectMedia, SkillCategory, Skill

# Register your models here.
@admin.register(Education)
class EducationAdmin(TabbedTranslationAdmin):
    list_display = ("title", "organization", "start_date", "end_date", "is_visible")

class ExperiencePointInline(TranslationStackedInline):
    model = ExperiencePoint
    extra = 1

@admin.register(Experience)
class ExperienceAdmin(TabbedTranslationAdmin):
    list_display = ("position", "organization", "start_date", "end_date", "is_visible")
    inlines = [ExperiencePointInline]

@admin.register(Language)
class LanguageAdmin(TabbedTranslationAdmin):
    list_display = ("name", "level")

class SocialLinkInline(admin.TabularInline):
    model = SocialLink
    extra = 1

@admin.register(Profile)
class ProfileAdmin(TabbedTranslationAdmin):
    list_display = ("name", "job_title", "email")
    inlines = [SocialLinkInline]

class ProjectMediaInline(TranslationTabularInline):
    model = ProjectMedia
    extra = 1

@admin.register(Project)
class ProjectAdmin(TabbedTranslationAdmin):
    list_display = ("title", "is_visible")
    inlines = [ProjectMediaInline]

@admin.register(SkillCategory)
class SkillCategoryAdmin(TabbedTranslationAdmin):
    list_display = ("name",)

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "level")