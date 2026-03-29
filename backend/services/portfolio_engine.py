def analyze_portfolio(data):
    total_invested = 0
    total_current = 0

    breakdown = []

    for asset in data.assets:
        invested = asset.invested
        current = asset.current

        total_invested += invested
        total_current += current

        roi = ((current - invested) / invested * 100) if invested else 0

        breakdown.append({
            "name": asset.name,
            "roi": round(roi, 2)
        })

    total_roi = ((total_current - total_invested) / total_invested * 100) if total_invested else 0

    return {
        "total_invested": total_invested,
        "total_current": total_current,
        "total_roi": round(total_roi, 2),
        "assets": breakdown
    }