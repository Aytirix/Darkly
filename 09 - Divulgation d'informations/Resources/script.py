#!/usr/bin/env python3
import html.parser, sys, urllib.parse, urllib.request
from collections import deque
from pathlib import Path

BASE_URL = "http://10.18.200.38/.hidden/"
RESULTS_FILE = Path(__file__).with_name("results.txt")


def fetch(url):
	"""Télécharge et retourne le contenu textuel d'une URL."""
	req = urllib.request.Request(url, headers={"User-Agent": "curl/7.88"})
	with urllib.request.urlopen(req, timeout=10) as r:
		return r.read().decode("utf-8", errors="replace")


def get_links(content):
	"""Extrait et retourne tous les liens <a href=...> présents dans le HTML."""

	class P(html.parser.HTMLParser):
		links = []

		def handle_starttag(self, tag, attrs):
			if tag == "a":
				self.links += [v for k, v in attrs if k == "href" and v]

	p = P()
	p.feed(content)
	return p.links


def crawl(base_url):
	"""
    Parcourt récursivement les répertoires à partir de base_url.
    Pour chaque fichier README trouvé, enregistre son contenu sur une seule ligne.
    Retourne la liste triée des entrées (url + contenu).
    """
	visited, queue, lines = set(), deque([base_url]), []
	while queue:
		url = queue.popleft()
		if url in visited: continue
		visited.add(url)
		try:
			page = fetch(url)
		except Exception as e:
			print(f"WARN: {url}: {e}", file=sys.stderr)
			continue
		for href in get_links(page):
			target = urllib.parse.urljoin(url, href)
			if href.endswith("/") and href not in ("../", "./"): queue.append(target)
			elif href.rstrip("/").split("/")[-1].lower().startswith("readme") and not href.endswith("/"):
				try:
					lines.append(f"{target} {' '.join(fetch(target).splitlines()).strip()}")
				except Exception as e:
					print(f"WARN: {target}: {e}", file=sys.stderr)
	return sorted(lines)


def main():
	"""
    Point d'entrée du script.
   	lance le crawl, écrit les résultats
    dans results.txt et affiche les lignes contenant le mot 'flag'.
    """
	lines = crawl(BASE_URL)
	RESULTS_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
	flags = [l for l in lines if "flag" in l.lower()]
	print("\n".join(flags) if flags else "Aucune ligne avec 'flag'")
	print(f"{len(lines)} lignes ecrites dans {RESULTS_FILE.name}")


if __name__ == "__main__":
	raise SystemExit(main())
