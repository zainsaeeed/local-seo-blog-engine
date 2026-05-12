"""JSON-LD schema validation.

Performs structural validation against schema.org rules. Catches the common
errors before submission to Google Rich Results Test:
    - Missing required @context, @type, headline, datePublished, author, publisher
    - Date format errors (must be ISO 8601)
    - URL format errors (must be absolute)
    - Type mismatches (e.g., LocalBusiness where SelfStorage expected)
    - Empty arrays where items required (e.g., FAQPage with no questions)

Does NOT replace Google's Rich Results Test; that should be run on the live URL
after publication. This catches the structural errors at engine time.

Usage:
    python tools/schema_validate.py --input schema.json --output validation.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


REQUIRED_FIELDS = {
    "Article": ["@context", "@type", "headline", "datePublished", "author", "publisher"],
    "BlogPosting": ["@context", "@type", "headline", "datePublished", "author", "publisher"],
    "NewsArticle": ["@context", "@type", "headline", "datePublished", "author", "publisher"],
    "FAQPage": ["@context", "@type", "mainEntity"],
    "HowTo": ["@context", "@type", "name", "step"],
    "BreadcrumbList": ["@context", "@type", "itemListElement"],
    "SelfStorage": ["@context", "@type", "name", "address"],
    "LocalBusiness": ["@context", "@type", "name", "address"],
    "Product": ["@context", "@type", "name"],
    "Organization": ["@context", "@type", "name"],
    "Person": ["@type", "name"],  # @context optional when nested
    "AggregateRating": ["@type", "ratingValue", "reviewCount"],
    "Review": ["@type", "reviewBody", "author"],
    "PostalAddress": ["@type", "streetAddress", "addressLocality", "addressCountry"],
    "VideoObject": ["@context", "@type", "name", "description", "thumbnailUrl", "uploadDate"],
}

DATE_REGEX = re.compile(r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}(:\d{2})?(Z|[+-]\d{2}:?\d{2})?)?$")
URL_REGEX = re.compile(r"^https?://", re.IGNORECASE)


def validate_object(obj: dict, path: str = "$") -> list[dict]:
    errors: list[dict] = []
    if not isinstance(obj, dict):
        errors.append({"path": path, "level": "error", "message": "not an object"})
        return errors

    schema_type = obj.get("@type")
    if not schema_type:
        errors.append({"path": path, "level": "error", "message": "missing @type"})
        return errors

    # Required fields
    required = REQUIRED_FIELDS.get(schema_type, [])
    for field in required:
        if field not in obj:
            errors.append({
                "path": f"{path}.{field}",
                "level": "error",
                "message": f"required field missing for @type={schema_type}",
            })

    # Date format check
    for date_field in ("datePublished", "dateModified", "uploadDate"):
        if date_field in obj:
            v = obj[date_field]
            if not isinstance(v, str) or not DATE_REGEX.match(v):
                errors.append({
                    "path": f"{path}.{date_field}",
                    "level": "error",
                    "message": f"invalid ISO 8601 date: {v}",
                })

    # URL format check (absolute URLs required)
    url_fields = ["url", "image", "logo", "thumbnailUrl", "@id"]
    for f in url_fields:
        if f in obj:
            v = obj[f]
            if isinstance(v, str) and not URL_REGEX.match(v):
                errors.append({
                    "path": f"{path}.{f}",
                    "level": "error",
                    "message": f"URL must be absolute (http/https): {v}",
                })
            elif isinstance(v, dict) and v.get("@type") == "ImageObject" and "url" in v:
                if not URL_REGEX.match(v["url"]):
                    errors.append({
                        "path": f"{path}.{f}.url",
                        "level": "error",
                        "message": f"ImageObject url must be absolute: {v['url']}",
                    })

    # FAQPage validation
    if schema_type == "FAQPage":
        entities = obj.get("mainEntity", [])
        if not isinstance(entities, list) or len(entities) == 0:
            errors.append({
                "path": f"{path}.mainEntity",
                "level": "error",
                "message": "FAQPage requires non-empty mainEntity array",
            })
        else:
            for i, q in enumerate(entities):
                if not isinstance(q, dict):
                    continue
                if q.get("@type") != "Question":
                    errors.append({
                        "path": f"{path}.mainEntity[{i}]",
                        "level": "error",
                        "message": "FAQPage mainEntity items must be @type=Question",
                    })
                if "name" not in q or not q["name"].strip():
                    errors.append({
                        "path": f"{path}.mainEntity[{i}].name",
                        "level": "error",
                        "message": "Question requires non-empty name",
                    })
                ans = q.get("acceptedAnswer", {})
                if not isinstance(ans, dict) or ans.get("@type") != "Answer":
                    errors.append({
                        "path": f"{path}.mainEntity[{i}].acceptedAnswer",
                        "level": "error",
                        "message": "Question requires acceptedAnswer of @type=Answer",
                    })
                elif "text" not in ans or not ans["text"].strip():
                    errors.append({
                        "path": f"{path}.mainEntity[{i}].acceptedAnswer.text",
                        "level": "error",
                        "message": "Answer requires non-empty text",
                    })

    # Article publisher should ideally be Organization or SelfStorage
    if schema_type in ("Article", "BlogPosting", "NewsArticle"):
        publisher = obj.get("publisher")
        if isinstance(publisher, dict):
            ptype = publisher.get("@type")
            if ptype not in ("Organization", "SelfStorage", "LocalBusiness"):
                errors.append({
                    "path": f"{path}.publisher.@type",
                    "level": "warning",
                    "message": f"publisher @type {ptype} unusual; expected Organization or SelfStorage",
                })
            errors.extend(validate_object(publisher, f"{path}.publisher"))
        author = obj.get("author")
        if isinstance(author, dict):
            errors.extend(validate_object(author, f"{path}.author"))
        elif isinstance(author, list):
            for i, a in enumerate(author):
                if isinstance(a, dict):
                    errors.extend(validate_object(a, f"{path}.author[{i}]"))

    # AggregateRating numerical sanity
    if schema_type == "AggregateRating":
        rv = obj.get("ratingValue")
        rc = obj.get("reviewCount")
        try:
            if rv is not None and not (1 <= float(rv) <= 5):
                errors.append({
                    "path": f"{path}.ratingValue",
                    "level": "error",
                    "message": f"ratingValue must be 1-5: {rv}",
                })
        except (TypeError, ValueError):
            errors.append({
                "path": f"{path}.ratingValue",
                "level": "error",
                "message": f"ratingValue not numeric: {rv}",
            })
        try:
            if rc is not None and int(rc) < 0:
                errors.append({
                    "path": f"{path}.reviewCount",
                    "level": "error",
                    "message": f"reviewCount must be non-negative: {rc}",
                })
        except (TypeError, ValueError):
            errors.append({
                "path": f"{path}.reviewCount",
                "level": "error",
                "message": f"reviewCount not numeric: {rc}",
            })

    return errors


def validate(payload) -> dict:
    """Validate either a single object or a @graph wrapper."""
    all_errors: list[dict] = []
    blocks: list[dict] = []
    if isinstance(payload, list):
        blocks = payload
    elif isinstance(payload, dict):
        if "@graph" in payload and isinstance(payload["@graph"], list):
            blocks = payload["@graph"]
        else:
            blocks = [payload]
    else:
        return {
            "status": "error",
            "errors": [{"path": "$", "level": "error", "message": "payload not object/array"}],
        }

    for i, block in enumerate(blocks):
        all_errors.extend(validate_object(block, f"$[{i}]"))

    fatal = [e for e in all_errors if e["level"] == "error"]
    return {
        "status": "PASS" if not fatal else "FAIL",
        "block_count": len(blocks),
        "block_types": [b.get("@type") for b in blocks if isinstance(b, dict)],
        "error_count": len(fatal),
        "warning_count": sum(1 for e in all_errors if e["level"] == "warning"),
        "findings": all_errors,
    }


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    args = p.parse_args()

    if not args.input.exists():
        print(f"error: input file not found: {args.input}", file=sys.stderr)
        return 2

    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        result = {
            "status": "FAIL",
            "errors": [{"path": "$", "level": "error", "message": f"json parse error: {e}"}],
        }
    else:
        result = validate(payload)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print(f"Schema validation: {result['status']}")
    if result.get("block_count"):
        print(f"  blocks: {result['block_count']} ({', '.join(result.get('block_types', []))})")
    if result.get("error_count"):
        print(f"  errors: {result['error_count']}")
        for e in result["findings"][:5]:
            if e["level"] == "error":
                print(f"    {e['path']}: {e['message']}")
        if result["error_count"] > 5:
            print(f"    ... and {result['error_count'] - 5} more")

    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
