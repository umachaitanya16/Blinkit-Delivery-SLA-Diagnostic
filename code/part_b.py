import sys
sys.path.insert(0, ".")

import helpers
from pathlib import Path
import pandas as pd
from part_a import load_and_clean

script_dir = Path(__file__).resolve().parent

def summarise(df, column):
    orders = df.groupby(column)['order_id'].count()
    on_time_pct= df.groupby(column)['on_time'].mean()*100
    mean_delivery_min= df.groupby(column)['delivery_min'].mean()
    val = pd.DataFrame({'orders': orders,
                      'on_time_pct': on_time_pct,
                      'mean_delivery_min': mean_delivery_min})
    sorted_table = val.sort_values(by='on_time_pct', ascending=True)
    return sorted_table

counts,df = load_and_clean()

def main():
    df['cell']= df['cluster'] + ' | '+ df['band'] 
    summarised_cell = summarise(df,'cell')
    cell_table = summarised_cell[summarised_cell['orders']>=150]

    band_table = summarise(df,'band')
    category_table = summarise(df,'category')
    cluster_table = summarise(df,'cluster')

    cells_with_150_or_more = len(cell_table)
    bottleneck_1 = cell_table.index[0]
    bottleneck_1_on_time_pct = cell_table['on_time_pct'].iloc[0]
    bottleneck_2 = cell_table.index[1]
    bottleneck_2_on_time_pct = cell_table['on_time_pct'].iloc[1]
    bottleneck_3 = cell_table.index[2]
    bottleneck_3_on_time_pct = cell_table['on_time_pct'].iloc[2]
    fourth_lowest_cell = cell_table.index[3]
    fourth_lowest_on_time_pct = cell_table['on_time_pct'].iloc[3]
    lowest_band = band_table.index[0]
    lowest_band_on_time_pct = band_table['on_time_pct'].iloc[0]
    lowest_category = category_table.index[0]
    lowest_category_on_time_pct = category_table['on_time_pct'].iloc[0]
    lowest_cluster = cluster_table.index[0]
    lowest_cluster_on_time_pct = cluster_table['on_time_pct'].iloc[0]
    bottleneck_orders = int(cell_table['orders'].iloc[:3].sum())
    is_bottleneck = df['cell'].isin([bottleneck_1, bottleneck_2, bottleneck_3])
    bottleneck_minutes = df['delivery_min'][is_bottleneck]
    rest_minutes = df['delivery_min'][~is_bottleneck]
    print(len(bottleneck_minutes), len(rest_minutes))
    test1_mean_a, test1_mean_b, test1_t, test1_df, test1_p_one_tail = helpers.welch_test(rest_minutes,bottleneck_minutes)
    test1_reject_h0 = test1_p_one_tail < 0.05

    #Test-2
    thane_minutes = df['delivery_min'][df['cluster'] == 'Thane']
    powai_minutes = df['delivery_min'][df['cluster'] == 'Powai']
    print(len(thane_minutes))
    print(len(powai_minutes))
    test2_mean_a, test2_mean_b, test2_t, test2_df, test2_p_one_tail = helpers.welch_test(thane_minutes,powai_minutes)
    test2_reject_h0 = test2_p_one_tail < 0.05


    return cell_table, band_table, category_table, cluster_table,{
    'cells_with_150_or_more': cells_with_150_or_more,
    'bottleneck_1': bottleneck_1,
    'bottleneck_1_on_time_pct': bottleneck_1_on_time_pct,
    'bottleneck_2': bottleneck_2,
    'bottleneck_2_on_time_pct': bottleneck_2_on_time_pct,
    'bottleneck_3': bottleneck_3,
    'bottleneck_3_on_time_pct': bottleneck_3_on_time_pct,
    'fourth_lowest_cell': fourth_lowest_cell,
    'fourth_lowest_on_time_pct': fourth_lowest_on_time_pct,
    'lowest_band': lowest_band,
    'lowest_band_on_time_pct': lowest_band_on_time_pct,
    'lowest_category': lowest_category,
    'lowest_category_on_time_pct': lowest_category_on_time_pct,
    'lowest_cluster': lowest_cluster,
    'lowest_cluster_on_time_pct': lowest_cluster_on_time_pct,
    'bottleneck_orders' : bottleneck_orders,
    'test1_mean_a':test1_mean_a, 
    'test1_mean_b':test1_mean_b,
    'test1_t':test1_t,
    'test1_df':test1_df,
    'test1_p_one_tail':test1_p_one_tail, 
    'test1_reject_h0':test1_reject_h0,
    'test2_mean_a':test2_mean_a, 
    'test2_mean_b':test2_mean_b,
    'test2_t':test2_t,
    'test2_df':test2_df,
    'test2_p_one_tail':test2_p_one_tail, 
    'test2_reject_h0':test2_reject_h0
    }

if __name__ == "__main__":
    cell_table, band_table, category_table, cluster_table,val = main()
    part_b_cell_table_file_path = script_dir.parent/'outputs'/'part_b_cell_table.csv'
    part_b_cell_table_file_path.parent.mkdir(parents=True, exist_ok=True)
    cell_table.to_csv(part_b_cell_table_file_path, index_label="cell", float_format="%.4f")

    part_b_band_table_file_path = script_dir.parent/'outputs'/'part_b_band_table.csv'
    part_b_band_table_file_path.parent.mkdir(parents=True, exist_ok=True)
    band_table.to_csv(part_b_band_table_file_path, index_label="band", float_format="%.4f")

    part_b_category_table_file_path = script_dir.parent/'outputs'/'part_b_category_table.csv'
    part_b_category_table_file_path.parent.mkdir(parents=True, exist_ok=True)
    category_table.to_csv(part_b_category_table_file_path, index_label="category", float_format="%.4f")

    part_b_cluster_table_file_path = script_dir.parent/'outputs'/'part_b_cluster_table.csv'
    part_b_cluster_table_file_path.parent.mkdir(parents=True, exist_ok=True)
    cluster_table.to_csv(part_b_cluster_table_file_path, index_label="cluster", float_format="%.4f")

    print(val)
    part_b_results_file_path = script_dir.parent/'outputs'/'part_b_results.txt'
    part_b_results_file_path.parent.mkdir(parents=True, exist_ok=True)
    with open(part_b_results_file_path, 'w') as f_out:
        for key,value in val.items():
            print(key,value)
            print((f"{key} = {helpers.fmt(value)}"), file=f_out)    