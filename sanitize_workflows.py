
import json
from pathlib import Path
from copy import deepcopy

ROOT = Path(__file__).resolve().parent
SOURCE_DIR = ROOT / "workflows"
OUTPUT_DIR = ROOT / "workflows-public"

FILES = [
    "TechShop_Product_Data.json",
    "TechShop_Order_Management.json",
    "IA_Assist.json",
    "TechShop_Order_Modify.json",
    "TechShop_Order_Cancel.json",
]

def sanitize(obj):
    """Nettoie les références sensibles sans toucher aux IDs des nœuds."""

    if isinstance(obj, list):
        return [sanitize(item) for item in obj]

    if not isinstance(obj, dict):
        return obj

    cleaned = {}

    for key, value in obj.items():

        # Références internes ou informations de connexion
        if key in ("credentials", "cachedResultUrl", "webhookId"):
            continue

        # Identifiant du Google Spreadsheet
        if key == "documentId" and isinstance(value, dict):
            document = sanitize(value)
            document["value"] = "REPLACE_WITH_GOOGLE_SHEET_ID"
            document["mode"] = "id"
            cleaned[key] = document
            continue

        # Référence vers un autre workflow n8n
        if key == "workflowId":
            if isinstance(value, dict):
                workflow = sanitize(value)
                workflow["value"] = "REPLACE_WITH_IMPORTED_WORKFLOW_ID"
                cleaned[key] = workflow
            else:
                cleaned[key] = "REPLACE_WITH_IMPORTED_WORKFLOW_ID"
            continue

        cleaned[key] = sanitize(value)

    return cleaned


def main():
    missing = [name for name in FILES if not (SOURCE_DIR / name).exists()]

    if missing:
        print("ERREUR : fichiers manquants dans workflows/:")
        for name in missing:
            print(f" - {name}")
        return

    OUTPUT_DIR.mkdir(exist_ok=True)

    for filename in FILES:
        source = SOURCE_DIR / filename
        destination = OUTPUT_DIR / filename

        try:
            with source.open("r", encoding="utf-8") as file:
                original = json.load(file)

            public_copy = sanitize(deepcopy(original))

            # Nettoyage des métadonnées propres à l'instance
            public_copy.pop("id", None)
            public_copy.pop("versionId", None)
            public_copy.pop("webhookId", None)

            if isinstance(public_copy.get("meta"), dict):
                public_copy["meta"].pop("instanceId", None)
                public_copy["meta"]["templateCredsSetupCompleted"] = False

            with destination.open("w", encoding="utf-8") as file:
                json.dump(
                    public_copy,
                    file,
                    ensure_ascii=False,
                    indent=2
                )

            print(f"OK : {filename}")

        except (json.JSONDecodeError, OSError, TypeError) as error:
            print(f"ERREUR : {filename} : {error}")

    print("\nNettoyage terminé.")
    print(f"Dossier de destination : {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
