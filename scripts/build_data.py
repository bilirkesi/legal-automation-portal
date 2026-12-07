import os, json, glob

def build():
    modules_dir = "okf/modules"
    out_summary = []
    for mod in sorted(os.listdir(modules_dir)):
        chap_dir = os.path.join(modules_dir, mod, "chapters")
        if os.path.isdir(chap_dir):
            chapters = sorted(glob.glob(os.path.join(chap_dir, "*.md")))
            out_summary.append({"module": mod, "chapter_count": len(chapters)})
    os.makedirs("data", exist_ok=True)
    with open("data/build_manifest.json", "w", encoding="utf-8") as f:
        json.dump({"modules": out_summary}, f, ensure_ascii=False, indent=2)
    print("Derleme tamamlandi:", out_summary)

if __name__ == "__main__":
    build()
