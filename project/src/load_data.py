from pathlib import Path


def load_data(path=Path(__file__).parent.parent / 'data' / 'airbnb.csv') -> tuple[list[str], list[dict[str: float | int | str]]]:
    rows = []

    with open(path, 'r', encoding='utf-8') as f:
        first_line = f.readline().strip()
        head = first_line.split(',')

        int_cols = {
            'is_shared_room', 'is_private_room', 'num_bedrooms', 'is_superhost', 'is_business_listing'
        }
        float_cols = {
            'price_total', 'max_guests', 'cleanliness_score','guest_satisfaction_score', 'distance_city_center', 'distance_metro',
            'attraction_index', 'attraction_index_norm', 'restaurant_index', 'restaurant_index_norm',
            'longitude', 'latitude', 'Crime_Index', 'Safety_Index', 'Monthly_Average_Net_salary',
            'Meal_at_Inexpensive_Restaurant',
            'Taxi_price_per_Km', 'Monthly_basic_utilities', 'Monthly_Rent_One_Bedroom_CC',
            'Monthly_Rent_One_bedroom_OCC',
            'Monthly_Rent_Three_Bedroom_CC', 'Monthly_Rent_Three_Bedroom_OCC', 'Proximity_Index'
        }

        for line in f:
            line = line.strip()
            if not line:
                continue

            parts = line.split(',')
            row = {}

            for name, value in zip(head, parts):
                value = value.strip()

                if name in int_cols:
                    value = int(value)
                elif name in float_cols:
                    value = float(value)

                row[name] = value

            rows.append(row)

    return head, rows
