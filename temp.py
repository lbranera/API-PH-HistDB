import pandas as pd

df = pd.read_csv('provincial.csv')
observation = pd.read_csv('observation.csv')
geography = pd.read_csv('geography.csv')

observation_id = len(observation) + 1
new_observations = []

for index, row in df.iterrows():
    geography_id = geography.loc[geography['name'] == row['unit'], 'id'].values[0]
    years = [1903, 1916, 1918]
    sources = [13, 14, 15]
    for year, source in zip(years, sources):

        if not pd.isna(row[str(year)]):

            new_observation = {
                'id': observation_id,
                'dataset_id': 6,
                'geography_id': geography_id,
                'year': year,
                'value': int(row[str(year)]),
                'source_id': source,
            }

            observation_id += 1
            new_observations.append(new_observation)

observation = pd.concat([observation, pd.DataFrame(new_observations)], ignore_index=True)
observation.to_csv('observation.csv', index=False)

