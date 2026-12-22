import sys
sys.path.insert(0, ".")

import helpers
from pathlib import Path
import pandas as pd

script_dir = Path(__file__).resolve().parent
def cluster_clean(text):
    clusters = { 'andheri':"Andheri",'andheri w':"Andheri" ,  "powai":"Powai",  'thane':'Thane',
                'koramangala':'Koramangala', 'kormangala':'Koramangala',
                'whitefield':'Whitefield','white field':'Whitefield',
                'hsr':'HSR Layout', 'hsr layout':  'HSR Layout'}
 
    cleaned_clusters_key = text.strip().lower()
    return clusters[cleaned_clusters_key]
def clean_category(text):
    cleaned_category=text.strip().lower().replace(' and ',' & ').title()
    return cleaned_category
def extract_order_hour(ts):
    return int(ts[11:13])
def band_from_hour(hour):
    if hour>=6 and hour<=10:
        return 'Morning'
    elif hour>=11 and hour<=14:
        return 'Lunch'
    elif hour>=15 and hour<=18:
        return 'Afternoon'
    elif hour>=19 and hour<=22:
        return 'Evening'
def is_on_time(delivery_min):
    if delivery_min<=10:
        return 1
    else:
        return 0
def is_on_time_strict(delivery_min):
    if delivery_min<10:
        return 1
    else:
        return 0
def is_fruits_veg(category):
    if category=='Fruits & Vegetables':
        return 1
    else:
        return 0
def is_evening_peak(band):
    if band=='Evening':
        return 1
    else:
        return 0

#['order_id', 'store_id', 'cluster', 'city', 'category', 'order_ts', 'items', 'distance_km', 'riders_per_open_order', 'delivery_min']
def load_and_clean():
   
    file_path = script_dir.parent/'data'/'orders_raw.csv'
    df = helpers.load_csv(file_path)
    raw_rows = len(df)
    df = helpers.drop_exact_duplicates(df)
    rows_after_dedupe = len(df)
    duplicate_rows = raw_rows- rows_after_dedupe
    #print(df.columns.tolist())
    blank_delivery_min_bool = df['delivery_min'].isnull()
    blank_delivery_min = int((blank_delivery_min_bool).sum())
    impossible_delivery = int((df['delivery_min']>90).sum())
    impossible_distance = int((df['distance_km']>10).sum())
    distinct_cluster_spellings_before = helpers.count_distinct(df['cluster'])
    distinct_category_spellings_before = helpers.count_distinct(df['category'])
    df['cluster']=df['cluster'].map(cluster_clean)
    df['category']=df['category'].map(clean_category)
    distinct_cluster_after = helpers.count_distinct(df['cluster'])
    distinct_category_after = helpers.count_distinct(df['category'])
    median_valid_delivery= df.loc[df['delivery_min']<=90, 'delivery_min'].median()
    median_valid_distance = df.loc[df['distance_km']<=10, 'distance_km'].median()
    df.loc[df['delivery_min']>90, 'delivery_min']=median_valid_delivery
    df.loc[df['distance_km']>10, 'distance_km']=median_valid_distance
    df= df.dropna(subset=['delivery_min'])
    rows_clean = len(df)
    df['order_hour'] = df['order_ts'].map(extract_order_hour)
    df['order_date'] = pd.to_datetime(df['order_ts']).dt.normalize()
    df['band'] = df['order_hour'].map(band_from_hour)
    df['on_time']=df['delivery_min'].map(is_on_time)
    df['on_time_strict']=df['delivery_min'].map(is_on_time_strict)
    df['fruits_veg']=df['category'].map(is_fruits_veg)
    df['evening_peak']=df['band'].map(is_evening_peak)
    on_time_pct = df['on_time'].mean()*100
    on_time_pct_strict =df['on_time_strict'].mean()*100
    distinct_order_dates = helpers.count_distinct(df['order_date'])
    fruits_veg_orders= int(df['fruits_veg'].sum())
    evening_peak_orders= int(df['evening_peak'].sum())
    orders_mumbai= int((df['city']=='Mumbai').sum())
    orders_bengaluru= int((df['city']=='Bengaluru').sum())
    mean_delivery_min = df['delivery_min'].mean()
    median_delivery_min = df['delivery_min'].median()
    
    return {
            'raw_rows': raw_rows,
            'duplicate_rows': duplicate_rows,
            'rows_after_dedupe': rows_after_dedupe,
            'blank_delivery_min': blank_delivery_min,
            'impossible_delivery': impossible_delivery,
            'impossible_distance': impossible_distance,
            'distinct_cluster_spellings_before': distinct_cluster_spellings_before,
            'distinct_category_spellings_before': distinct_category_spellings_before,
            'distinct_cluster_after': distinct_cluster_after,
            'distinct_category_after': distinct_category_after,
            'median_valid_delivery':median_valid_delivery,
            'median_valid_distance': median_valid_distance,
            'rows_clean':rows_clean,
            'distinct_order_dates':distinct_order_dates,
            'orders_mumbai': orders_mumbai,
            'orders_bengaluru': orders_bengaluru,
            'on_time_pct':on_time_pct,
            'on_time_pct_strict':on_time_pct_strict,
            'mean_delivery_min': mean_delivery_min,
            'median_delivery_min': median_delivery_min,
            'fruits_veg_orders': fruits_veg_orders,
            'evening_peak_orders': evening_peak_orders
            }, df


if __name__ == "__main__":
    # call the function and print what it returns
    counts,df = load_and_clean()
    print(counts)
    #print(df)
    part_a_results_file_path = script_dir.parent/'outputs'/'part_a_results.txt'
    part_a_results_file_path.parent.mkdir(parents=True, exist_ok=True)
    with open(part_a_results_file_path, 'w') as f_out:
        for key,value in counts.items():
            print(key,value)
            print((f"{key} = {helpers.fmt(value)}"), file=f_out)