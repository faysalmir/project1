import json
import urllib.parse
import urllib.request

UA = "FastPayment-Research/1.0 (academic research verification)"

def get_text(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json,text/html,*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, dict(r.headers), r.read()

def get_json(url):
    _, _, raw = get_text(url)
    return json.loads(raw.decode("utf-8"))

def main():
    # 1. Mendeley datasets
    for ds in ["vkpwndz8wr", "5j2xtjv7mt"]:
        print(f"\n=== MENDELEY {ds} ===")
        try:
            d = get_json(f"https://data.mendeley.com/public-api/datasets/{ds}")
            print("DOI:", d.get("doi", {}).get("id"))
            print("Version:", d.get("version"))
            print("Name:", d.get("name"))
            print("License:", d.get("license"))
            print("Publish date:", d.get("publish_date"))
            print("Categories:", [c.get("label") for c in d.get("categories", [])])
            print("Description:", (d.get("description") or "")[:500])
            print("Files:")
            for f in d.get("files", []):
                cd = f.get("content_details", {})
                print(f"  - {f.get('filename')} | size={f.get('size')} | sha256={cd.get('sha256_hash')} | id={f.get('id')}")
                print(f"    download_url={cd.get('download_url')}")
        except Exception as e:
            print("ERROR:", type(e).__name__, e)

    # 2. Mendeley search via public-api/search?q=
    for q in ["Two roads to decoupling from the Fed", "sovereign CDS", "5-year CDS emerging"]:
        print(f"\n=== MENDELEY SEARCH: {q} ===")
        for ep in [
            f"https://data.mendeley.com/public-api/search?query={urllib.parse.quote(q)}",
            f"https://data.mendeley.com/api/datasets-v2?search={urllib.parse.quote(q)}",
            f"https://api.data.mendeley.com/datasets?search={urllib.parse.quote(q)}",
        ]:
            try:
                d = get_json(ep)
                res = d.get("results") or d.get("data", {}).get("results") or (d if isinstance(d, list) else [])
                print(f"  EP {ep} -> {len(res)} results")
                for it in res[:8]:
                    print(f"    * {it.get('id')} | {it.get('doi',{}).get('id')} | {it.get('name')}")
                break
            except Exception as e:
                print(f"  EP {ep} ERR: {e}")

    # 3. GitHub repos
    for repo in ["JFernandoGR/CDS5Y", "AliAltintas64/Empirical-Analysis-of-Turkeys-Sovereign-CDS-Spreads"]:
        print(f"\n=== GITHUB {repo} ===")
        def walk(url, depth=0):
            items = get_json(url)
            for it in items:
                print("  " * depth + f"{it.get('type')}: {it.get('path')} | size={it.get('size')} | dl={it.get('download_url')}")
                if it.get("type") == "dir" and depth < 3:
                    walk(it.get("url"), depth + 1)
        try:
            walk(f"https://api.github.com/repos/{repo}/contents")
        except Exception as e:
            print("ERROR:", e)

    # 4. Banxico script tags
    print("\n=== BANXICO SCRIPTS ===")
    try:
        _, _, raw = get_text("https://www.banxico.org.mx/TablasWeb/informes-trimestrales/abril-junio-2021/17CAD279-D121-499B-B07D-1105955AB9DC.html")
        html = raw.decode("utf-8", errors="replace")
        import re
        for m in re.finditer(r"<script[^>]*>.*?</script>", html, flags=re.S):
            print(m.group(0)[:1200])
            print("---")
    except Exception as e:
        print("ERROR:", e)

if __name__ == "__main__":
    main()
