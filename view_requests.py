from database import get_connection

connection = get_connection()
cursor = connection.cursor()

cursor.execute("""
    SELECT id, user_id, name, phone, address, waste_type,
           collection_date, instructions, status, sync_source,
           latitude, longitude, location_label, location_source, maps_url,
           created_at, completed_at
    FROM collection_requests
    ORDER BY created_at DESC
""")

requests = cursor.fetchall()

if requests:
    print(f"\n=======================================================")
    print(f"   COMMUNITY WASTE COLLECTION REQUESTS (Total: {len(requests)})")
    print(f"=======================================================\n")

    for item in requests:
        print(f"Request ID:      #{item['id']}")
        print(f"User ID:         {item['user_id'] or 'Guest/Unassigned'}")
        print(f"Resident Name:   {item['name']}")
        print(f"Contact Phone:   {item['phone']}")
        print(f"Address:         {item['address']}")
        print(f"Waste Stream:    {item['waste_type']}")
        print(f"Collection Date: {item['collection_date']}")
        print(f"Instructions:    {item['instructions'] or 'None'}")
        print(f"Status:          {item['status']}")
        print(f"Sync Source:     {item['sync_source'] or 'direct'}")
        if item['latitude'] is not None and item['longitude'] is not None:
            print(f"Location Pin:    {item['latitude']:.6f}, {item['longitude']:.6f} ({item['location_source'] or 'gps'})")
            print(f"Location Label:  {item['location_label'] or 'N/A'}")
            print(f"Google Maps URL: {item['maps_url'] or 'N/A'}")
        else:
            print(f"Location Pin:    Registered Address ({item['location_label'] or item['address']})")
        print(f"Created At:      {item['created_at']}")
        print(f"Completed At:    {item['completed_at'] or 'Pending'}")
        print("-------------------------------------------------------")
else:
    print("\nNo collection requests found in database.")

connection.close()
