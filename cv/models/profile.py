from django.db import models
from django.utils.translation import gettext_lazy as _
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import FileExtensionValidator


class Profile(models.Model):
    name = models.CharField(max_length=120)
    job_title = models.CharField(max_length=160)
    summary = models.TextField()
    photo = models.ImageField(upload_to="profile/", blank=True)
    email = models.EmailField()
    phone = PhoneNumberField(blank=True)
    location = models.CharField(max_length=120, blank=True)

    class Meta:
        verbose_name = _("profile")
        verbose_name_plural = _("profiles")

    def __str__(self):
        return f"{self.name} - {self.job_title}"


class SocialLink(models.Model):
    profile = models.ForeignKey(
        Profile, on_delete=models.CASCADE, related_name="social_links"
    )
    name = models.CharField(max_length=60)
    url = models.URLField()
    icon = models.FileField(
        upload_to="social/",
        validators=[FileExtensionValidator(["svg"])],
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name = _("social link")
        verbose_name_plural = _("social links")

    def __str__(self):
        return self.name