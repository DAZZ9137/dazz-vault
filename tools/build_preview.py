# index.html의 스타일·그리기 함수를 그대로 가져와 예시 데이터로 미리보기 페이지(preview.html)를 만든다.
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / "index.html").read_text()
css = s[s.index("<style>") + 7:s.index("</style>")]
js = s.split('<script type="module">')[1].split("</script>")[0]
def grab(a, b):
    i = js.index(a); return js[i:js.index(b, i)]
parts = "\n".join([
    grab("const esc =", "const b64 ="),
    js[js.index("function cardBrand("):js.index("\n", js.index("function cardBrand("))],
    grab("const last4 =", "function copyLine") if "const last4 =" in js else "",
    grab("const ISSUER_COLOR", "function renderList(){"),
    grab("function kv(", "async function openDetail"),
])
html = (root / "tools" / "preview_template.html").read_text()
html = html.replace("/*__CSS__*/", css).replace("/*__APP__*/", parts)
(root / "preview.html").write_text(html)
print("preview.html", len(html))
