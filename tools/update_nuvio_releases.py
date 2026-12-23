#!/usr/bin/env python3
"""Refresh official Nuvio release metadata used by the static catalogue.

The GitHub Action runs this script on a schedule. It changes only release
metadata and keeps the hand-written tutorials, classifications and warnings.
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "site-data.json"
API = "https://api.github.com/repos/{repo}/releases/latest"

SOURCES = {
    "nuvio_tv": "NuvioMedia/NuvioTV",
    "nuvio_mobile": "NuvioMedia/NuvioMobile",
    "nuvio_desktop": "NuvioMedia/NuvioDesktop",
    # NuvioWeb currently redirects to this official repository.
    "nuvio_smart": "NuvioMedia/NuvioTVSmart",
    "nuvio_plus_tv": "homelessbrian/NuvioPlusIPTV",
    "nuvio_plus_mobile": "homelessbrian/NuvioPlusIPTV-Mobile",
    "alder": "aradhyas8/Alder",
    "ipvio_stream": "Emrodev/IPVIO-Stream",
    "nyxplayer": "kunai974/nyx-player",
}


def fetch_release(repo: str) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Assistant-Installation-release-sync",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = Request(
        API.format(repo=repo),
        headers=headers,
    )
    with urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if not payload.get("tag_name") or not payload.get("html_url"):
        raise RuntimeError(f"Réponse GitHub incomplète pour {repo}")
    return payload


def apply_release(app: dict, release: dict, repo: str) -> None:
    app["release_version"] = release["tag_name"]
    app["release_date"] = (release.get("published_at") or release.get("created_at") or "")[:10]
    app["release_url"] = release["html_url"]
    app["release_source_url"] = f"https://github.com/{repo}"
    app["release_provider"] = "GitHub Releases"
    app["release_assets"] = [
        {"name": asset["name"], "url": asset["browser_download_url"]}
        for asset in release.get("assets", [])
        if asset.get("name") and asset.get("browser_download_url")
    ]
    if not app.get("release_notes"):
        app["release_notes"] = [{
            "title": "Version publiée par l’éditeur",
            "body": f"La version {release['tag_name']} a été récupérée automatiquement depuis la dernière release GitHub. Ouvre le lien officiel pour voir les fichiers et les notes complètes.",
        }]
    # Keep every support redirect on the current official release page.
    for device in app.get("devices", []):
        app.setdefault("links", {})[device] = release["html_url"]
        for row in app.setdefault("distribution_links", {}).setdefault(device, []):
            # Keep the explicit rolling NuvioWeb redirect; it must always
            # resolve to the latest Web/Tizen/webOS release, not a pinned tag.
            if len(row) >= 2 and "github.com" in row[1] and "NuvioWeb" not in row[0]:
                row[1] = release["html_url"]
        support = app.setdefault("platform_support", {}).get(device)
        if support:
            support["checked_on"] = app["release_date"] or datetime.now(timezone.utc).date().isoformat()
            support["evidence_url"] = release["html_url"]


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    original_generated_at = data.get("generated_at")
    before = json.dumps(data, ensure_ascii=False, sort_keys=True)
    summaries = []
    for app_id, repo in SOURCES.items():
        release = fetch_release(repo)
        apply_release(data["apps"][app_id], release, repo)
        summaries.append(f"{app_id}={release['tag_name']}")
    source_urls = {app_id: f"https://github.com/{repo}/releases/latest" for app_id, repo in SOURCES.items()}
    source_urls["nuvio_smart"] = "https://github.com/NuvioMedia/NuvioWeb/releases/latest"
    data["release_sync"] = {
        "mode": "GitHub Actions automatique",
        "schedule": "Quotidien, puis au déclenchement manuel",
        "workflow": ".github/workflows/update-catalog-releases.yml",
        "script": "tools/update_nuvio_releases.py",
        "sources": source_urls,
        "documentation": "https://nuvio.tv/docs",
    }
    changed = json.dumps(data, ensure_ascii=False, sort_keys=True) != before
    if changed:
        data["generated_at"] = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        DATA_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Mise à jour publiée : " + "; ".join(summaries))
    else:
        # Keep the original timestamp so GitHub Actions has nothing to commit.
        data["generated_at"] = original_generated_at
        print("Aucune nouvelle release : " + "; ".join(summaries))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:  # noqa: BLE001 - make the Action log actionable
        print(f"Échec de la synchronisation des releases : {error}", file=sys.stderr)
        raise
