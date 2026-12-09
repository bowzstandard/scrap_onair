from html import escape, unescape


def on_page_context(context, *, page, config, nav):
    if page.file.src_uri != "index.md":
        return

    articles = sorted(
        (entry.file for entry in nav.pages
         if entry.file.src_uri.startswith("articles/")),
        key=lambda file: file.src_uri,
    )
    if not articles:
        page.content += "<p>公開中の記事はありません。</p>"
        return

    items = []
    for article in articles:
        url = escape(article.url_relative_to(page.file))
        # MkDocs preserves HTML entities in titles extracted from headings.
        title = escape(unescape(article.page.title))
        items.append(f'<li><a href="{url}">{title}</a></li>')
    page.content += "<ul>" + "".join(items) + "</ul>"
