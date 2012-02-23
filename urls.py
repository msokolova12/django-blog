from django.conf.urls import patterns, include, url
from django.contrib import admin
from blog import feeds
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

admin.autodiscover()

urlpatterns = patterns('',
    url(r'^$', 'blog.views.post_list',
        name='blog_post_list'),
    url(r'^post/(?P<slug>[-\w]+)/$', 'blog.views.post',
        name='blog_post'),
    url(r'^archive/$', 'blog.views.post_archive',
        name='blog_post_archive'),
    url(r'^feeds/atom/$', feeds.feed, name='blog_feed'),
    url(r'^admin/', include(admin.site.urls)),
)

urlpatterns += staticfiles_urlpatterns()
