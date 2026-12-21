from django.contrib.syndication.views import Feed
from django.urls import reverse
from blog.models import Post

class LatestEntriesFeed(Feed):
    title = "وبلاگ من"
    link = "/blog/"
    description = "آخرین پست‌های وبلاگ"

    def items(self):
        return Post.objects.filter(status=1).order_by('-published_date')[:5]

    def item_title(self, item):
        return item.title

    def item_description(self, item):
        return item.content  # <--- به جای description

    def item_link(self, item):
        return reverse('blog:single', args=[item.pk])
