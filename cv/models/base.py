from django.db import models
from django.utils.formats import date_format
from django.utils.translation import gettext_lazy as _


class TimelineEntry(models.Model):
    """Campos compartidos para experience y education"""
    organization = models.CharField(max_length=120)
    organization_url = models.URLField(blank=True)
    logo = models.ImageField(upload_to="logos/", blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    year_only = models.BooleanField(default=False)
    is_visible = models.BooleanField(default=True)

    class Meta:
        abstract = True
        ordering = ["-start_date"]

    @property
    def period(self):
        fmt = "Y" if self.year_only else "M Y"
        start = date_format(self.start_date, fmt)

        if self.end_date is None:
            return f"{start} - {_('Present')}"

        end = date_format(self.end_date, fmt)
        return start if start == end else f"{start} - {end}"

    def __str__(self):
        return f"{self.organization} | {self.period}"
    