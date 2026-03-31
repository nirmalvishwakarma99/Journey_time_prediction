from src.preprocessing import df

start_station = input("Enter start station: ").upper()
end_station   = input("Enter end station: ").upper()


def is_valid(group):
    if start_station in group['Station_Code'].values and end_station in group['Station_Code'].values:
        
        sn_start = group.loc[group['Station_Code'] == start_station, 'SN'].iloc[0]
        sn_end   = group.loc[group['Station_Code'] == end_station, 'SN'].iloc[0]
        
        return sn_start < sn_end
    
    return False


valid_trains = df.groupby('Train_No').filter(is_valid)


routes = []



for train_no, group in valid_trains.groupby('Train_No'):

    start_row = group[group['Station_Code'] == start_station].iloc[0]
    end_row   = group[group['Station_Code'] == end_station].iloc[0]

    distance = end_row['Distance'] - start_row['Distance']
    stops    = end_row['SN'] - start_row['SN']

    routes.append((train_no, distance, stops))


if len(routes) > 0:
    best_route = min(routes, key=lambda x: (x[2], x[1]))

    train_no, distance, stops = best_route

    print("Selected Train:", train_no)
    print("Distance:", distance)
    print("Stops:", stops)
else:
    print("No valid route found")

