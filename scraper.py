import requests
from bs4 import BeautifulSoup
import os

URLS = [
    "https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm",
    "https://www.planalto.gov.br/ccivil_03/leis/l8078.htm"
]

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def clean_text(soup):
    # Remove scripts e estilos
    for tag in soup(["script", "style"]):
        tag.decompose()

    text = soup.get_text(separator="\n")

    # Remove linhas vazias
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    return "\n".join(lines)


def scrape():
    os.makedirs("data", exist_ok=True)

    for i, url in enumerate(URLS):
        print(f"[INFO] Baixando: {url}")

        try:
            res = requests.get(url, headers=HEADERS, timeout=15)

            if res.status_code != 200:
                print(f"[ERRO] Status code: {res.status_code}")
                continue

            res.encoding = "utf-8"

            soup = BeautifulSoup(res.text, "html.parser")

            text = clean_text(soup)

            if len(text) < 1000:
                print("[WARN] Texto muito pequeno, pode ter falhado")

            file_path = f"data/doc_{i}.txt"

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(text)

            print(f"[OK] Salvo em: {file_path} ({len(text)} caracteres)")

        except Exception as e:
            print(f"[ERRO] Falha ao processar {url}: {e}")


if __name__ == "__main__":
    scrape()