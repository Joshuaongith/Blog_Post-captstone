from flask import Flask, render_template
from post import get_post, all_posts


app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html", posts=all_posts)

@app.route('/post/<int:post_id>')
def blog_post(post_id):
    blog = get_post(post_id)
    return render_template("post.html", blog=blog)


if __name__ == "__main__":
    app.run(debug=True)
