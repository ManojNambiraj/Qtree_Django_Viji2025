from Home.models import Post
from django.core.management.base import BaseCommand

class Command(BaseCommand):

    def handle(self, *args, **options):
        titles = [
            "Post 1",
            "Post 2",
            "Post 3",
            "Post 4",
            "Post 5",
            "Post 6",
            "Post 7",
            "Post 8",
            "Post 9",
            "Post 10",
        ]

        contents = [
            "Content1 of the blog posts",
            "Content2 of the blog posts",
            "Content3 of the blog posts",
            "Content4 of the blog posts",
            "Content5 of the blog posts",
            "Content6 of the blog posts",
            "Content7 of the blog posts",
            "Content8 of the blog posts",
            "Content9 of the blog posts",
            "Content10 of the blog posts",
        ]

        img_urls = [
            "https://picsum.photos/id/1/800/400",
            "https://picsum.photos/id/2/800/400",
            "https://picsum.photos/id/3/800/400",
            "https://picsum.photos/id/4/800/400",
            "https://picsum.photos/id/5/800/400",
            "https://picsum.photos/id/6/800/400",
            "https://picsum.photos/id/7/800/400",
            "https://picsum.photos/id/8/800/400",
            "https://picsum.photos/id/9/800/400",
            "https://picsum.photos/id/10/800/400",
        ]

        for title, content, img_url in zip(titles, contents, img_urls):
            Post.objects.create(title = title, content = content, img_url = img_url)

        self.stdout.write(self.style.SUCCESS("Data inserted Successfully"))