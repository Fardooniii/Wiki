# CS50W Wiki – Online Encyclopedia

This project is a **Wikipedia-like online encyclopedia** built with **Django, Python, HTML, and CSS**. It allows users to browse, search, create, and edit encyclopedia entries stored in **Markdown**, which are converted to HTML for display.

Features include:  
- **View Entries:** Each page at `/wiki/TITLE` displays the contents of that encyclopedia entry. If the entry doesn’t exist, an error page is shown.  
- **Index Page:** Lists all entries with clickable links to their pages.  
- **Search:** Sidebar search box lets users search for entries. Exact matches redirect to the entry page; partial matches show a results page listing all matching entries.  
- **Create New Page:** Users can add new entries with a title and Markdown content. Duplicate titles trigger an error.  
- **Edit Page:** Users can edit existing entries. The textarea is pre-populated with the current Markdown content.  
- **Random Page:** Loads a random entry from the encyclopedia.  
- **Markdown to HTML Conversion:** Entries are written in Markdown and converted to HTML for display. Can use the `markdown2` package (`pip3 install markdown2`) or implement manually.

**How to run the project:**  
- Download and unzip the distribution code  
- Open terminal and `cd` into the `wiki` directory  
- Run `python manage.py makemigrations`  
- Run `python manage.py migrate`  
- Run `python manage.py runserver`  
- Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser to start using the encyclopedia
