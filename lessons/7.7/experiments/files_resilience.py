"""L7.7: Multi-format Files API ingestion validation & per-file isolation."""

ALLOWED_MIME = {"application/pdf", "text/plain", "image/png", "image/jpeg"}
MAX_BYTES = 32 * 1024 * 1024  # 32 MB Files API document cap

BATCH = [
    {"name": "policy.txt",       "mime": "text/plain",      "size": 14_200,
     "head": b"Refund",          "text_chars": 14_200},
    {"name": "handbook.pdf",     "mime": "application/pdf", "size": 480_000,
     "head": b"%PDF-1.7",        "text_chars": 92_400},
    {"name": "scan_receipt.pdf", "mime": "application/pdf", "size": 1_900_000,
     "head": b"%PDF-1.4",        "text_chars": 0},
    {"name": "corrupt.pdf",      "mime": "application/pdf", "size": 210_000,
     "head": b"<html>404",       "text_chars": 0},
    {"name": "dump.bin",         "mime": "application/octet-stream",
     "size": 55_000_000,         "head": b"\x00\x01",       "text_chars": 0},
]


def ingest_one(doc):
    if doc["mime"] not in ALLOWED_MIME:
        raise ValueError(f"unsupported_mime:{doc['mime']}")
    if doc["size"] > MAX_BYTES:
        raise ValueError(f"file_too_large:{doc['size']}_bytes")
    if doc["mime"] == "application/pdf" and not doc["head"].startswith(b"%PDF-"):
        raise ValueError("corrupt_pdf_magic_header")
    if doc["mime"] == "application/pdf" and doc["text_chars"] == 0:
        return {"file": doc["name"], "route": "vision_ocr_fallback", "status": "WARN_SCANNED"}
    return {"file": doc["name"], "route": "files_api_upload", "status": "OK"}


succeeded, failed = [], []
print("=== MULTI-FORMAT FILES API BATCH (PER-DOCUMENT ISOLATION) ===")
for item in BATCH:
    try:
        res = ingest_one(item)
        succeeded.append(res)
        print(f"  [PASS] {res['file']:<18} | {res['status']:<12} -> {res['route']}")
    except ValueError as err:
        failed.append({"file": item["name"], "reason": str(err)})
        print(f"  [SKIP] {item['name']:<18} | ISOLATED     -> {err}")

print(f"\n  Summary: {len(succeeded)} ingested/routed, {len(failed)} quarantined "
      f"(batch did NOT abort)")
