# Orlando Rental Market Analysis (Near UCF)

## Problem Statement
Incoming and current UCF students face a critical housing decision: live close to campus and potentially pay a premium, or live farther out and absorb commute costs and time. A lot of students make this decision based on word of mouth from peers or limited browsing of online listing sites, not raw data. My project asks: what does the Orlando rental market actually look like for students, and what should you expect to pay based on your needs?

## Objective
Analyze apartment rental listings in the Orlando, FL area to uncover pricing patterns by bedroom count and square footage, and explore whether proximity to UCF correlates with rental price.

## Dataset
- Source: Apartments for Rent Classified (Kaggle)
- 10,000 US rental listings filtered to 34 Orlando, FL listings
- 22 features including price, bedrooms, bathrooms, square footage, and 
  geographic coordinates

## Key Findings
- 1-bedroom apartments near Orlando/UCF average ~$1,100/month
- 5-bedroom units average ~$3,000/month
- Visualized positive relationship between square footage and rental price
- Larger units (4-5 bedrooms) show higher price-per-room, suggesting splitting costs with roommates may be more economical for students

## Data Limitation & Insight
During analysis, a key data quality issue I found was that listings used city-level coordinates instead of exact address coordinates, meaning all Orlando listings mapped to the same geographic point. This prevented a true distance-from-UCF price gradient from being calculated which is a limitation that would need to be addressed in future iterations using address-level data.

## Visualizations
![Price vs Square Footage](price_vs_sqft.png)
![Average Rent by Bedrooms](avg_price_by_bedrooms.png)

## Tools Used
- Python 3, pandas, matplotlib, seaborn

## Author
Jessica Terrero