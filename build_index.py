import os
import html

MATHS_DIR = "maths"
OUTPUT_FILE = "index.html"

# Order determines button order on each card
RESOURCE_TYPES = [
    ("_presentation.html", "Presentation", "btn-primary"),
    ("_worksheet.html", "Worksheet", "btn-secondary"),
    ("_worksheet_A4.pdf", "Printable PDF", "btn-outline"),
]

def get_topic_meta(topic_slug: str):
    slug_lower = topic_slug.lower()
    if "geometry" in slug_lower:
        return "icon-geometry", "△", "Shapes &amp; Space", "Explore shapes, angles, area, and spatial reasoning."
    if "fraction" in slug_lower or "decimal" in slug_lower:
        return "icon-fractions", "½", "Numbers", "Master place value, conversions, and operations."
    return "icon-default", "∑", "Mathematics", "Interactive slides, practice problems, and printable sheets."

def group_files_by_topic():
    if not os.path.isdir(MATHS_DIR):
        return {}

    topics = {}
    for fname in sorted(os.listdir(MATHS_DIR)):
        for suffix, label, btn_class in RESOURCE_TYPES:
            if fname.endswith(suffix):
                topic_slug = fname[: -len(suffix)]
                if topic_slug not in topics:
                    topics[topic_slug] = {}
                topics[topic_slug][suffix] = f"{MATHS_DIR}/{fname}"
                break

    return topics

def build_cards():
    topics = group_files_by_topic()
    cards_html = []

    for topic_slug, resources in sorted(topics.items()):
        title = html.escape(topic_slug.replace("_", " ").title())
        icon_class, icon_char, tag, description = get_topic_meta(topic_slug)

        buttons = []
        for suffix, label, btn_class in RESOURCE_TYPES:
            if suffix in resources:
                href = resources[suffix]
                target = ' target="_blank" rel="noopener"' if suffix.endswith(".pdf") else ""
                buttons.append(
                    f'<a class="btn {btn_class}" href="{href}"{target}>{label}</a>'
                )

        buttons_block = "\n              ".join(buttons)

        card = f"""        <li class="card">
          <div>
            <div class="card-top">
              <div class="icon-box {icon_class}" aria-hidden="true">{icon_char}</div>
              <span class="tag">{tag}</span>
            </div>
            <h3>{title}</h3>
            <p>{description}</p>
          </div>
          <div class="btn-group">
              {buttons_block}
          </div>
        </li>"""
        cards_html.append(card)

    return cards_html, len(cards_html)

def main():
    cards, count = build_cards()
    cards_block = "\n".join(cards)
    topic_label = "1 Topic" if count == 1 else f"{count} Topics"

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>My Students’ Playground</title>
  <style>
    :root {{
      --bg: #f0f4ff;
      --surface: #ffffff;
      --text: #1e293b;
      --muted: #64748b;
      --primary: #4f46e5;
      --primary-hover: #4338ca;
      --secondary: #0ea5e9;
      --secondary-hover: #0284c7;
      --border: #e2e8f0;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
      background-color: var(--bg);
      background-image: radial-gradient(#cbd5e1 1px, transparent 1px);
      background-size: 24px 24px;
      color: var(--text);
      line-height: 1.5;
    }}
    main {{ max-width: 820px; margin: 0 auto; padding: 3rem 1.25rem 4rem; }}
    .hero {{
      background: linear-gradient(135deg, #4f46e5 0%, #0ea5e9 100%);
      color: #ffffff;
      padding: 2.25rem 2rem;
      border-radius: 20px;
      box-shadow: 0 12px 24px -6px rgba(79, 70, 229, 0.25);
      margin-bottom: 2.5rem;
    }}
    .hero-badge {{
      display: inline-block;
      background: rgba(255, 255, 255, 0.2);
      backdrop-filter: blur(4px);
      padding: 0.3rem 0.85rem;
      border-radius: 999px;
      font-size: 0.8rem;
      font-weight: 700;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      margin-bottom: 0.75rem;
    }}
    h1 {{ margin: 0 0 0.5rem; font-size: 2.15rem; font-weight: 800; letter-spacing: -0.02em; }}
    .hero p {{ margin: 0; font-size: 1.05rem; color: rgba(255, 255, 255, 0.92); max-width: 540px; }}
    .section-header {{ display: flex; align-items: center; justify-content: space-between; margin-bottom: 1.25rem; }}
    h2 {{ margin: 0; font-size: 1.25rem; font-weight: 700; color: var(--text); }}
    .lesson-count {{
      font-size: 0.85rem;
      font-weight: 600;
      color: var(--primary);
      background: #e0e7ff;
      padding: 0.25rem 0.75rem;
      border-radius: 999px;
    }}
    .card-grid {{
      list-style: none;
      padding: 0;
      margin: 0;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 1.25rem;
    }}
    .card {{
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 18px;
      padding: 1.5rem;
      transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), border-color 0.2s ease, box-shadow 0.2s ease;
    }}
    .card:hover {{
      transform: translateY(-4px);
      border-color: var(--primary);
      box-shadow: 0 14px 28px -8px rgba(15, 23, 42, 0.12);
    }}
    .card-top {{ display: flex; align-items: center; justify-content: space-between; margin-bottom: 1rem; }}
    .icon-box {{
      width: 52px;
      height: 52px;
      border-radius: 14px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.65rem;
      font-weight: 800;
    }}
    .icon-fractions {{ background: #fef3c7; color: #d97706; }}
    .icon-geometry {{ background: #dcfce7; color: #16a34a; }}
    .icon-default {{ background: #e0e7ff; color: #4f46e5; }}
    .tag {{
      font-size: 0.75rem;
      font-weight: 700;
      padding: 0.25rem 0.65rem;
      border-radius: 8px;
      background: #f1f5f9;
      color: var(--muted);
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }}
    .card h3 {{ margin: 0 0 0.4rem; font-size: 1.25rem; font-weight: 700; color: var(--text); }}
    .card p {{ margin: 0 0 1.4rem; font-size: 0.92rem; color: var(--muted); }}
    .btn-group {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem;
    }}
    .btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      padding: 0.5rem 0.85rem;
      border-radius: 10px;
      font-size: 0.85rem;
      font-weight: 700;
      text-decoration: none;
      transition: background-color 0.15s ease, transform 0.15s ease;
    }}
    .btn:active {{ transform: scale(0.97); }}
    .btn-primary {{ background: var(--primary); color: #ffffff; }}
    .btn-primary:hover {{ background: var(--primary-hover); }}
    .btn-secondary {{ background: #e0f2fe; color: #0369a1; }}
    .btn-secondary:hover {{ background: #bae6fd; }}
    .btn-outline {{ background: #f8fafc; color: var(--text); border: 1.5px solid var(--border); }}
    .btn-outline:hover {{ background: #f1f5f9; border-color: #cbd5e1; }}
  </style>
</head>
<body>
  <main>
    <header class="hero">
      <div class="hero-badge">Interactive Learning Hub</div>
      <h1>My Students’ Playground</h1>
      <p>Explore visual lessons, interactive slides, and hands-on math concepts at your own pace.</p>
    </header>
    <section aria-labelledby="maths-heading">
      <div class="section-header">
        <h2 id="maths-heading">Maths Topics</h2>
        <span class="lesson-count">{topic_label}</span>
      </div>
      <ul class="card-grid">
{cards_block}
      </ul>
    </section>
  </main>
</body>
</html>
"""
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(page_html)

if __name__ == "__main__":
    main()
