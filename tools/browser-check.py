"""Optional end-to-end smoke test; supply an installed Chromium or Playwright browser."""
import argparse
import tempfile
import threading
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CASES = [('Bhandari Theorem 10 poset polytope counterexample', 'poset-facet-gap'),
 ('maximal strong Sidon set 513', 'maximal-strong-sidon-set-513'),
 ('fewer LZ77 tokens larger compressed size', 'lz77-token-count-encoded-size'),
 ('linear scalarization unsupported solutions', 'scalarization'),
 ('common large prime divisors binomial coefficients', 'common-large-prime-binomial-coefficients'),
 ('can a smaller static workspace leave peak memory unchanged',
  'static-bss-versus-peak-resident-memory'),
 ('why does a faster time lower the reward', 'pareto-score-nonmonotonicity'),
 ('when does the neighborhood force extra edges in a half', 'sparse-halves-clebsch-blowups'),
 ('两个二项式系数 共同 素数', 'common-large-prime-binomial-coefficients'),
 ('更少 token 更多 字节', 'lz77-token-count-encoded-size'),
 ('submarine espresso recipe marscarpone', None)]

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--chromium", help="path to an installed Chromium binary")
    args = args.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder)
        (base / "An-Afternoon-of-Compute").symlink_to(ROOT / "docs", target_is_directory=True)
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(base)))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}/An-Afternoon-of-Compute/"
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch(executable_path=args.chromium)
                page = browser.new_page()
                page.goto(url)
                assert page.locator(".pick").count() == 4
                assert page.locator(".brand").get_attribute("href") == "https://github.com/HuanHuanHuanFFF/An-Afternoon-of-Compute"
                assert not page.locator("footer").count()
                page.locator(".dusk a").click()
                page.wait_for_url(url + "#top")
                page.locator(".explore a").click()
                page.wait_for_url(url + "catalog/")
                assert page.locator(".records li").count() > 0
                for query, slug in CASES:
                    page.locator("#q").fill(query)
                    found = page.locator(".records li:not([hidden]) > a").evaluate_all(
                        "(links) => links.map(a => a.getAttribute('href'))")
                    if slug is None:
                        assert not found, (query, found)
                    else:
                        assert found and found[0] == f"../results/{slug}/", (query, found[:3])
                    print(f"{query}: {len(found)} matches")
                for suffix, dest in [("#topics", "topics/"), ("#catalog", "catalog/"), ("#q", "catalog/#q")]:
                    page.goto(url + suffix, wait_until="commit")
                    page.wait_for_url(url + dest)
                page.close()
                for width, height in [(375, 812), (1440, 900)]:
                    ctx = browser.new_context(viewport={"width": width, "height": height}, java_script_enabled=False)
                    page = ctx.new_page()
                    for suffix in ("", "catalog/", "topics/", "topics/lossless-compression/", "results/poset-facet-gap/",
                                   "results/maximal-strong-sidon-set-513/", "results/lz77-token-count-encoded-size/",
                                   "results/common-large-prime-binomial-coefficients/", "papers/"):
                        response = page.goto(url + suffix)
                        assert response and response.ok and page.locator("h1").is_visible(), suffix
                        overflow = page.locator("html").evaluate("(e) => e.scrollWidth - e.clientWidth")
                        assert overflow <= 0, (suffix, width, overflow)
                        if suffix.startswith("results/"):
                            assert page.get_by_text("How to check.", exact=True).is_visible()
                        if suffix == "results/poset-facet-gap/":
                            assert page.locator("math").count() and page.locator("pre").is_visible() and page.locator("img").is_visible()
                    ctx.close()
                    print("No-JavaScript navigation, article, equation, diagram and width checks passed:", width)
                browser.close()
        finally:
            server.shutdown()
            server.server_close()

if __name__ == "__main__":
    main()
