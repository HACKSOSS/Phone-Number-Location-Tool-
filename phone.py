import phonenumbers
from phonenumbers import geocoder, carrier, timezone

number = input("Enter phone number with country code (e.g. +967XXXXXXXXX): ")

try:
    parsed_number = phonenumbers.parse(number)

    # الدولة / الموقع التقريبي
    country = geocoder.description_for_number(parsed_number, "en")

    # شركة الاتصالات
    sim_carrier = carrier.name_for_number(parsed_number, "en")

    # المنطقة الزمنية
    time_zones = timezone.time_zones_for_number(parsed_number)

    print("\n📍 Country / Location:", country)
    print("📶 Carrier:", sim_carrier)
    print("⏰ Time Zones:", time_zones)

except:
    print("❌ Invalid phone number")