from django.shortcuts import render, redirect
from django.http import HttpResponse
from . import util
import random
import markdown2

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": f"The page '{title}' was not found."
        })
    html_content = markdown2.markdown(content)
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries(),
        "entry_title": title,
        "entry_content": html_content
    })

def search(request):
    query = request.GET.get("q", "")
    all_entries = util.list_entries()
    if query in all_entries:
        return redirect('entry', title=query)
    results = [entry for entry in all_entries if query.lower() in entry.lower()]
    return render(request, "encyclopedia/index.html", {
        "entries": all_entries,
        "search_results": results,
        "query": query
    })

def new(request):
    if request.method == "POST":
        title = request.POST.get("title", "")
        content = request.POST.get("content", "")
        if title in util.list_entries():
            return render(request, "encyclopedia/error.html", {
                "message": "An entry with this title already exists."
            })
        util.save_entry(title, content)
        return redirect('entry', title=title)
    return render(request, "encyclopedia/new.html")

def edit(request, title):
    if request.method == "POST":
        content = request.POST.get("content", "")
        util.save_entry(title, content)
        return redirect('entry', title=title)
    content = util.get_entry(title)
    return render(request, "encyclopedia/edit.html", {
        "title": title,
        "content": content
    })

def random_page(request):
    entries = util.list_entries()
    title = random.choice(entries)
    return redirect('entry', title=title)
