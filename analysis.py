import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from math import radians, cos, sin, asin, sqrt

df = pd.read_csv('apartments_for_rent_classified_10K.csv', sep=';', encoding='latin-1')

orlando = df[df['cityname'].str.contains('Orlando', case=False, na=False) & (df['state'] == 'FL')].copy()

# ucf campus coords
UCF_LAT = 28.6024
UCF_LON = -81.2001

# haversine formula accounts for Earth curvature more accurate than straight line distance
def haversine(lat, lon):
    lat1, lon1 = radians(UCF_LAT), radians(UCF_LON)
    lat2, lon2 = radians(lat), radians(lon)
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    return 2 * asin(sqrt(a)) * 3956

orlando['distance_from_ucf'] = orlando.apply(
    lambda row: haversine(row['latitude'], row['longitude']), axis=1)

print(orlando[['price', 'bedrooms', 'square_feet', 'distance_from_ucf']].sort_values('distance_from_ucf'))

plt.figure(figsize=(10, 6))
sns.scatterplot(data=orlando, x='square_feet', y='price', hue='bedrooms', palette='viridis', s=100)
plt.title('Orlando Rental Price vs Square Footage (Near UCF)')
plt.xlabel('Square Feet')
plt.ylabel('Monthly Rent (USD)')
plt.legend(title='Bedrooms')
plt.tight_layout()
plt.savefig('price_vs_sqft.png')
plt.show()
print("Chart saved!")

plt.figure(figsize=(8, 5))
avg_price = orlando.groupby('bedrooms')['price'].mean().reset_index()
sns.barplot(data=avg_price, x='bedrooms', y='price', palette='viridis')
plt.title('Average Monthly Rent by Bedroom Count in Orlando (Near UCF)')
plt.xlabel('Number of Bedrooms')
plt.ylabel('Average Monthly Rent (USD)')
plt.tight_layout()
plt.savefig('avg_price_by_bedrooms.png')
plt.show()
print("Chart 2 saved!")