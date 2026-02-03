import pandas as pd
import os
from sqlalchemy import create_engine

connection='postgresql+psycopg2://postgres:password@localhost:5432/database_name'
engine = create_engine(connection)

file_path = r'C:\Users\kalya\OneDrive\Desktop\Useful projects\to_load'
csv_list_details = []

for file in os.listdir(file_path):
    if file.endswith('.csv'):
        file_location = os.path.join(file_path, file)
        data_frame = pd.read_csv(file_location)
        data_frame['load_date'] = file.replace('.csv', "")
        csv_list_details.append(data_frame)
final_df =pd.concat(csv_list_details, ignore_index=True)
final_df.to_sql('Nepse_table',engine,if_exists='replace',index=False)