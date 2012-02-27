from django.db import models
from django.utils import timezone
import datetime


class Post(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    body = models.TextField(help_text="Markdown-ish, rendered client-side")
    created = models.DateTimeField(default=datetime.datetime.now)
    updated = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=False)

    class Meta:
        ordering = ("-created",)

    def __unicode__(self):
        return self.title

    @property
    def is_public(self):
        return self.published

    def get_absolute_url(self):
        return "/post/%s/" % self.slug


class Tag(models.Model):
    name = models.CharField(max_length=40, unique=True)

    def __unicode__(self):
        return self.name


class PostTags(models.Model):
    post = models.ForeignKey(Post, related_name="tags")
    tag = models.ForeignKey(Tag, related_name="posts")

    class Meta:
        unique_together = (("post", "tag"),)
