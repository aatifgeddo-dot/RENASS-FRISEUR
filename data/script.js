// Setup service catalog and pricing data
const salonServices = [
  { id: 1, category: "Herren", name: "Haarschnitt", price_eur: 20.0, duration_min: 30 },
  { id: 2, category: "Herren", name: "Bartpflege", price_eur: 12.0, duration_min: 20 },
  { id: 3, category: "Herren", name: "Komplettpaket", price_eur: 30.0, duration_min: 45 },
  { id: 4, category: "Kinder", name: "Kinderhaarschnitt", price_eur: 15.0, duration_min: 25 }
];

// Sample appointment bookings data
const appointments = [
  { booking_id: "BK-101", customer: "Lukas", service_id: 1, date: "2026-12-18" },
  { booking_id: "BK-102", customer: "Maximilian", service_id: 3, date: "2026-12-18" },
  { booking_id: "BK-103", customer: "Noah", service_id: 4, date: "2026-12-19" }
];

// Calculate daily revenue for a target date
function calculateDailyRevenue(bookings, services, targetDate) {
  const serviceMap = new Map(services.map(item => [item.id, item]));
  let total = 0.0;

  for (const booking of bookings) {
    if (booking.date === targetDate) {
      const service = serviceMap.get(booking.service_id);
      if (service) {
        total += service.price_eur;
      }
    }
  }

  return total;
}

const revenueToday = calculateDailyRevenue(appointments, salonServices, "2026-12-18");
console.log(`Estimated revenue for 2026-12-18: ${revenueToday.toFixed(2)} EUR`);

