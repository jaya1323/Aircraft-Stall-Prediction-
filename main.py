from data_generator import generate_flight_data
from preprocessing import prepare_data
from classical_models import train_model
from visualization import plot_data

def main():
    print("Generating data...")
    df = generate_flight_data(1000)

    print("Plotting data...")
    plot_data(df)

    print("Preparing data...")
    X_train, X_test, y_train, y_test = prepare_data(df)

    print("Training model...")
    model, acc = train_model(X_train, X_test, y_train, y_test)

    print(f"Model Accuracy: {acc:.2f}")

if __name__ == "__main__":
    main()
