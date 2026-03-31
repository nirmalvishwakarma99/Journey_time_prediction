from src.route_finder import routes
from models.predictor import predict_time

# choose best route


if len(routes) == 0:
    print("No direct train found between these stations")
else:
    best_route = min(routes, key=lambda x: (x[2], x[1]))

    train_no, distance, stops = best_route

    from models.predictor import predict_time

    time = predict_time(distance, stops)

    hours = int(time // 60)
    minutes = int(time % 60)

    print(f"Train: {train_no}")
    print(f"Estimated Time: {hours} hr {minutes} min")

