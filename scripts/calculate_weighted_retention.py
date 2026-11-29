import pandas as pd

xl1 = pd.ExcelFile('data/VELoop_Rewards_Data_01.xlsx')
xl2 = pd.ExcelFile('data/VELOOP_Simulated_User_Behavior_1000.xlsx')
u_base = xl1.parse('Users_1000_Clean')
d_base = xl2.parse('04_Daily_Activity')

u_base['cohort_month'] = pd.to_datetime(u_base['registration_datetime']).dt.to_period('M').astype(str)
u_base['reg_date'] = pd.to_datetime(u_base['registration_datetime']).dt.date
d_base['act_date'] = pd.to_datetime(d_base['activity_date']).dt.date

merged_ret = d_base.merge(u_base[['user_id', 'reg_date', 'cohort_month']], on='user_id', how='inner')
merged_ret['days_since_reg'] = (pd.to_datetime(merged_ret['act_date']) - pd.to_datetime(merged_ret['reg_date'])).dt.days
valid_ret = merged_ret[merged_ret['days_since_reg'] >= 0]

rows = []
for cm in sorted(u_base['cohort_month'].unique()):
    c_size = u_base[u_base['cohort_month'] == cm]['user_id'].nunique()
    c_data = valid_ret[valid_ret['cohort_month'] == cm]
    d1_cnt = c_data[c_data['days_since_reg'].isin([1, 2])]['user_id'].nunique()
    d7_cnt = c_data[c_data['days_since_reg'].isin([6, 7, 8])]['user_id'].nunique()
    d14_cnt = c_data[c_data['days_since_reg'].isin([13, 14, 15])]['user_id'].nunique()
    d30_cnt = c_data[c_data['days_since_reg'].isin(range(28, 33))]['user_id'].nunique()
    rows.append({
        'Cohort': cm, 'N0': c_size,
        'D1_users': d1_cnt, 'D1_pct': round((d1_cnt / c_size) * 100, 2),
        'D7_users': d7_cnt, 'D7_pct': round((d7_cnt / c_size) * 100, 2),
        'D14_users': d14_cnt, 'D14_pct': round((d14_cnt / c_size) * 100, 2),
        'D30_users': d30_cnt, 'D30_pct': round((d30_cnt / c_size) * 100, 2)
    })

df = pd.DataFrame(rows)
print("=== PER-COHORT RETENTION TABLE ===")
print(df.to_string(index=False))

mature = df[df['Cohort'] != '2026-09']
tot_n_mature = mature['N0'].sum()

print("\n=== MATURE COHORTS (APRIL - AUGUST 2026, N0 = 909) ===")
print(f"Total Mature N0: {tot_n_mature}")
print(f"D1  Users: {mature['D1_users'].sum()} -> Weighted D1:  {mature['D1_users'].sum()/tot_n_mature*100:.2f}% (vs Unweighted Mean: {mature['D1_pct'].mean():.2f}%)")
print(f"D7  Users: {mature['D7_users'].sum()} -> Weighted D7:  {mature['D7_users'].sum()/tot_n_mature*100:.2f}% (vs Unweighted Mean: {mature['D7_pct'].mean():.2f}%)")
print(f"D14 Users: {mature['D14_users'].sum()} -> Weighted D14: {mature['D14_users'].sum()/tot_n_mature*100:.2f}% (vs Unweighted Mean: {mature['D14_pct'].mean():.2f}%)")
print(f"D30 Users: {mature['D30_users'].sum()} -> Weighted D30: {mature['D30_users'].sum()/tot_n_mature*100:.2f}% (vs Unweighted Mean: {mature['D30_pct'].mean():.2f}%)")

tot_n_all = df['N0'].sum()
print("\n=== ALL COHORTS (INCLUDING IMMATURE SEPT 2026, N0 = 1000) ===")
print(f"Total All N0: {tot_n_all}")
print(f"D1  Users: {df['D1_users'].sum()} -> Combined Weighted D1:  {df['D1_users'].sum()/tot_n_all*100:.2f}% (vs Unweighted Mean: {df['D1_pct'].mean():.2f}%)")
print(f"D7  Users: {df['D7_users'].sum()} -> Combined Weighted D7:  {df['D7_users'].sum()/tot_n_all*100:.2f}% (vs Unweighted Mean: {df['D7_pct'].mean():.2f}%)")
print(f"D14 Users: {df['D14_users'].sum()} -> Combined Weighted D14: {df['D14_users'].sum()/tot_n_all*100:.2f}% (vs Unweighted Mean: {df['D14_pct'].mean():.2f}%)")
print(f"D30 Users: {df['D30_users'].sum()} -> Combined Weighted D30: {df['D30_users'].sum()/tot_n_all*100:.2f}% (vs Unweighted Mean: {df['D30_pct'].mean():.2f}%)")
