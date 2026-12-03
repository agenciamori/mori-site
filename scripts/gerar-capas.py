"""Gera as capas dos posts do blog (1200x630, .webp) a partir de scripts/capas/capa.html.

Uso (macOS, precisa do Google Chrome e do Pillow):  python3 scripts/gerar-capas.py
Para a onda 2, acrescente os posts novos em CAPAS e rode de novo.
"""
import os, subprocess, tempfile, urllib.parse
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELO = os.path.join(RAIZ, "scripts", "capas", "capa.html")
SAIDA = os.path.join(RAIZ, "src", "assets", "img", "blog")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# slug: (categoria, título, subtítulo, ícone)
CAPAS = {
    "como-aparecer-no-chatgpt": ("GEO", "Como aparecer no ChatGPT", "Guia para empresas de serviço, com o novo perfil de empresas", "chat"),
    "suporte-google-meu-negocio": ("Google Meu Negócio", "Suporte do Google Meu Negócio", "Como falar com o Google e resolver cada problema", "suporte"),
    "como-fazer-minha-empresa-aparecer-no-google": ("SEO Local", "Como fazer sua empresa aparecer no Google", "No Maps, na busca e nas respostas da IA", "mapa"),
    "google-meu-negocio-gratuito": ("Google Meu Negócio", "Google Meu Negócio é gratuito?", "O que é, como funciona e o que é pago", "preco"),
    "avaliacoes-google-meu-negocio": ("Avaliações", "Avaliações no Google Meu Negócio", "Como conseguir mais, responder e o que é proibido", "estrela"),
    "como-criar-google-meu-negocio": ("Google Meu Negócio", "Como criar o Google Meu Negócio", "Passo a passo com verificação por vídeo", "loja"),
    "o-que-e-nap-seo-local": ("SEO Local", "O que é NAP no SEO Local", "Nome, endereço e telefone iguais em todo lugar", "lista"),
}

os.makedirs(SAIDA, exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    for slug, (cat, titulo, sub, icone) in CAPAS.items():
        q = urllib.parse.urlencode({"cat": cat, "titulo": titulo, "sub": sub, "icone": icone})
        png = os.path.join(tmp, slug + ".png")
        subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--virtual-time-budget=6000", "--window-size=1200,630", f"--screenshot={png}",
                        f"file://{MODELO}?{q}"], check=True, capture_output=True)
        destino = os.path.join(SAIDA, f"capa-{slug}.webp")
        Image.open(png).convert("RGB").crop((0, 0, 1200, 630)).save(destino, "WEBP", quality=86)
        print("ok", destino)
