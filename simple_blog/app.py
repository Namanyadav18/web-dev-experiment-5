# Project Title : Simple Blog Platform
# Name         : Naman
# Date         : 2026-04-23
# Experiment   : 5

from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# In-memory blog post storage (list of dicts)
posts = [
    {
        'id': 1,
        'title': 'Welcome to My Blog',
        'content': 'This is the first post on this simple blog platform built with Flask!',
        'date': '2026-04-23'
    }
]
next_id = 2  # Auto-increment ID counter


# Route: Home — display all blog posts
@app.route('/')
def index():
    return render_template('index.html', posts=posts)


# Route: Create a new blog post (GET shows form, POST saves it)
@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        global next_id
        title   = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()

        # Validate inputs
        if not title or not content:
            return render_template('create.html', error='Title and content are required!')

        # Append new post to storage
        posts.append({
            'id':      next_id,
            'title':   title,
            'content': content,
            'date':    datetime.now().strftime('%Y-%m-%d')
        })
        next_id += 1
        return redirect(url_for('index'))

    return render_template('create.html', error=None)


# Route: Edit an existing blog post
@app.route('/edit/<int:post_id>', methods=['GET', 'POST'])
def edit(post_id):
    # Find post by ID
    post = next((p for p in posts if p['id'] == post_id), None)
    if not post:
        return redirect(url_for('index'))

    if request.method == 'POST':
        title   = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()

        if not title or not content:
            return render_template('edit.html', post=post, error='Title and content are required!')

        # Update post fields
        post['title']   = title
        post['content'] = content
        return redirect(url_for('index'))

    return render_template('edit.html', post=post, error=None)


# Route: Delete a blog post
@app.route('/delete/<int:post_id>')
def delete(post_id):
    global posts
    posts = [p for p in posts if p['id'] != post_id]
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
