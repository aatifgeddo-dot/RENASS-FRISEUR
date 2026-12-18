# Salon service catalog and pricing data
salon_services = [
    {"id": 1, "category": "Herren", "name": "Haarschnitt", "price_eur": 20.0, "duration_min": 30},
    {"id": 2, "category": "Herren", "name": "Bartpflege", "price_eur": 12.0, "duration_min": 20},
    {"id": 3, "category": "Herren", "name": "Komplettpaket", "price_eur": 30.0, "duration_min": 45},
    {"id": 4, "category": "Kinder", "name": "Kinderhaarschnitt", "price_eur": 15.0, "duration_min": 25},
]

# Sample appointment bookings data
appointments = [
    {"booking_id": "BK-101", "customer": "Lukas", "service_id": 1, "date": "2026-12-18"},
    {"booking_id": "BK-102", "customer": "Maximilian", "service_id": 3, "date": "2026-12-18"},
    {"booking_id": "BK-103", "customer": "Noah", "service_id": 4, "date": "2026-12-19"},
]

def calculate_daily_revenue(bookings, services, target_date):
    service_map = {item["id"]: item for item in services}
    total = 0.0
    for booking in bookings:
        if booking["date"] == target_date:
            service = service_map.get(booking["service_id"])
            if service:
                total += service["price_eur"]
    return total

# Export data to a JSON file (useful for loading into a web frontend)
with open("salon_data.json", "w", encoding="utf-8") as file:
    json.dump({"services": salon_services, "appointments": appointments}, file, indent=2)

revenue_today = calculate_daily_revenue(appointments, salon_services, "2026-12-18")
print(f"Estimated revenue for 2026-12-18: {revenue_today:.2f} EUR")

