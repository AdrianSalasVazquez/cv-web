from django.db import models
from django.utils.translation import gettext_lazy as _
from .skill import Skill
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator

class Project(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    url = models.URLField(blank=True)
    repo_url = models.URLField(blank=True)
    technologies = models.ManyToManyField(Skill, blank=True, related_name="projects")
    order = models.PositiveIntegerField(default=0)
    is_visible = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]
        verbose_name = _("project")
        verbose_name_plural = _("projects")

    def __str__(self):
        return self.title

    @property
    def gallery(self):
        """Images and videos, in order. Documents are listed separately."""
        return [media for media in self.media.all() if media.kind != "document"]

    @property
    def documents(self):
        return [media for media in self.media.all() if media.kind == "document"]


class ProjectMedia(models.Model):
    MEDIA_CHOICES = [
        ("image", _("Image")),
        ("video", _("Video")),
        ("document", _("Document")),
    ]
    project = models.ForeignKey(
        Project, on_delete=models.CASCADE, related_name="media"
    )
    kind = models.CharField(max_length=10, choices=MEDIA_CHOICES)
    file = models.FileField(
        upload_to="projects/", blank=True,
        validators=[FileExtensionValidator(
            ["jpg", "jpeg", "png", "webp", "gif", "mp4", "webm", "pdf"]
        )],
    )
    url = models.URLField(blank=True)
    title = models.CharField(max_length=120, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name = _("media item")
        verbose_name_plural = _("media")

    def clean(self):
        if not self.file and not self.url:
            raise ValidationError(_("Upload a file or provide a URL."))

    @property
    def source(self):
        return self.file.url if self.file else self.url