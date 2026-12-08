import os
from flask import Flask, render_template, request

app = Flask(__name__)


def analyze_seo(title, keyword, content):
    words = content.split()
    word_count = len(words)
    score = 0

    if 30 <= len(title) <= 60:
        score += 20
    if keyword and keyword.lower() in title.lower():
        score += 20
    if word_count >= 500:
        score += 20
    if keyword and keyword.lower() in content.lower():
        score += 20
    if title and keyword and content:
        score += 20

    remaining_words = max(0, 500 - word_count)
    suggestions = []

    if len(title) < 30:
        suggestions.append("Increase your SEO title length.")
    if len(title) > 60:
        suggestions.append("Reduce your SEO title length.")
    if keyword and keyword.lower() not in title.lower():
        suggestions.append("Add the target keyword to your title.")
    if remaining_words > 0:
        suggestions.append(f"Add {remaining_words} more words to your content.")
    if keyword and keyword.lower() not in content.lower():
        suggestions.append("Include the target keyword in your content.")

    return {
        "title": title,
        "keyword": keyword,
        "content": content,
        "word_count": word_count,
        "score": score,
        "remaining_words": remaining_words,
        "suggestions": suggestions,
    }


@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        action = request.form.get("action", "analyze")

        if action == "analyze":
            title = request.form.get("title", "").strip()
            keyword = request.form.get("keyword", "").strip()
            content = request.form.get("content", "").strip()

        elif action == "add_content":
            title = request.form.get("title", "").strip()
            keyword = request.form.get("keyword", "").strip()
            old_content = request.form.get("existing_content", "")
            additional_content = request.form.get("additional_content", "").strip()
            content = old_content.rstrip() + ("\n\n" if old_content.strip() else "") + additional_content

        elif action == "update_details":
            title = request.form.get("title", "").strip()
            keyword = request.form.get("keyword", "").strip()
            content = request.form.get("existing_content", "").strip()

        else:
            title = keyword = content = ""

        if not title or not keyword or not content.strip():
            result = {"error": "Title, keyword and content cannot be empty."}
        else:
            result = analyze_seo(title, keyword, content)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    # Local development only. Render/Gunicorn uses the exported app object.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
