from dp import knapsack
from greedy import greedy_route

def get_orders():
    n = int(input("Enter number of orders: "))
    profits = []
    weights = []

    for i in range(n):
        p = int(input(f"Enter profit for order {i+1}: "))
        w = int(input(f"Enter weight for order {i+1}: "))
        profits.append(p)
        weights.append(w)

    capacity = int(input("Enter delivery capacity: "))
    return profits, weights, capacity


def get_locations():
    n = int(input("Enter number of delivery locations: "))
    locations = []

    for i in range(n):
        loc = int(input(f"Enter location {i+1}: "))
        locations.append(loc)

    return locations


def main():
    while True:
        print("\n===== SMART DELIVERY OPTIMIZER =====")
        print("1. Calculate Maximum Profit ")
        print("2. Optimize Delivery Route ")
        print("3. Run Full Project")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            profits, weights, capacity = get_orders()
            result = knapsack(profits, weights, capacity)
            print("\n✅ Maximum Profit:", result)

        elif choice == '2':
            locations = get_locations()
            route = greedy_route(locations)
            print("\n✅ Optimized Route:", route)

        elif choice == '3':
            print("\n--- Running Full Project ---")
            
            profits, weights, capacity = get_orders()
            max_profit = knapsack(profits, weights, capacity)

            locations = get_locations()
            route = greedy_route(locations)

            print("\n===== FINAL RESULT =====")
            print("Maximum Profit:", max_profit)
            print("Optimized Route:", route)

        elif choice == '4':
            print("Exiting project...")
            break

        else:
            print("❌ Invalid choice! Try again.")


if __name__ == "__main__":
    main()