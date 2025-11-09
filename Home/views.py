from django.shortcuts import render
from django.http import HttpResponse
from .models import Post

# datas = [
#     {"id": 1, "title": "Post 1", "content": "Post 1 contents", "img_url": "https://picsum.photos/id/1/800/400"},
#     {"id": 2, "title": "Post 2", "content": "Post 2 contents", "img_url": "https://picsum.photos/id/2/800/400"},
#     {"id": 3, "title": "Post 3", "content": "Post 3 contents", "img_url": "https://picsum.photos/id/3/800/400"},
#     {"id": 4, "title": "Post 4", "content": "Post 4 contents", "img_url": "https://picsum.photos/id/4/800/400"},
#     {"id": 5, "title": "Post 5", "content": "Post 5 contents", "img_url": "https://picsum.photos/id/5/800/400"}
# ]

datas = Post.objects.all()

def index(request):

    page_title = "Blog Home Page"

    return render(request, "index.html", {"page_title": page_title, "datas": datas})

def details(request, id):
    # post = next((item for item in datas if item["id"]==id), None)

    post = Post.objects.get(pk=id)

    return render(request, "details.html", {"post": post})