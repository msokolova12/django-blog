django-blog
===========

My blog engine on Django 1.3, 2012. Single project, one
app (`blog`), SQLite. Kept running on Python 2.7.

Layout
------
    manage.py          entry point
    settings.py        project settings (dev)
    blog/models.py     Post, Tag
    blog/views.py      list + single post
    blog/feeds.py      atom feed
Run (dev)
---------

    python manage.py runserver
