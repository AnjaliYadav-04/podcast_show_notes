def format_show_notes(data):

    md = f"""
# 🎙️ Podcast Show Notes

## 📝 Episode Summary  
{data['summary']}

---

##  Chapters  
{"".join([f"- **{t}** — {desc}\n" for t, desc in data['chapters']])}

---

## Key Takeaways  
{"".join([f"- {t}\n" for t in data['takeaways']])}

---

## 🎤 Speakers  
{"".join([f"- {spk}: {role}\n" for spk, role in data['speakers'].items()])}

---

## 📢 SEO Keywords  
{", ".join(data['keywords'])}

---

## 📝 Full Transcript  
<details>
<summary>Click to expand</summary>

{data['transcript']}

</details>
"""

    return md
