import sys
sys.path.insert(0, ".")

import helpers
from pathlib import Path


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



#['order_id', 'store_id', 'cluster', 'city', 'category', 'order_ts', 'items', 'distance_km', 'riders_per_open_order', 'delivery_min']
def load_and_clean():
    script_dir = Path(__file__).resolve().parent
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
    return {
            'raw_rows': raw_rows,
            'rows_after_dedupe': rows_after_dedupe,
            'duplicate_rows': duplicate_rows,
            'blank_delivery_min': blank_delivery_min,
            'impossible_delivery': impossible_delivery,
            'impossible_distance': impossible_distance,
            'distinct_cluster_spellings_before': distinct_cluster_spellings_before,
            'distinct_category_spellings_before': distinct_category_spellings_before,
            'distinct_cluster_after': distinct_cluster_after,
            'distinct_category_after': distinct_category_after,
            'median_valid_delivery':median_valid_delivery,
            'median_valid_distance': median_valid_distance,
            'rows_clean':rows_clean
            }, df


if __name__ == "__main__":
    # call the function and print what it returns
    counts,df = load_and_clean()
    print(counts)
    print(df)
    