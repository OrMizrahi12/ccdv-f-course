"""Minimal reference pattern for response shaping & cursor pagination."""
import json

def shape_orders(raw_orders: list[dict], page_size: int = 3, offset: int = 0) -> dict:
    page = raw_orders[offset : offset + page_size]
    has_more = (offset + page_size) < len(raw_orders)
    return {
        "items": [
            {
                "order_id": o["order_id"],
                "status": o["status"],
                "total_usd": o["total_usd"],
            }
            for o in page
        ],
        "pagination": {
            "returned": len(page),
            "total_count": len(raw_orders),
            "has_more": has_more,
            "next_cursor": f"cursor_page_{(offset // page_size) + 2}_offset_{offset + page_size}" if has_more else None,
        },
    }

if __name__ == "__main__":
    sample = [
        {"order_id": f"ORD-{48200 + i}", "status": "shipped" if i % 3 else "delayed", "total_usd": round(49.0 + i * 3.5, 2)}
        for i in range(50)
    ]
    print(json.dumps(shape_orders(sample), indent=2))
