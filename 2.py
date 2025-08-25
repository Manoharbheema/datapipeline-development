import os
import sys
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer

def load_data(file_path):
    """Load data from a CSV file."""
    return pd.read_csv(file_path)

def preprocess_data(df):
    """Preprocess the data: handle missing values and scale features."""
    # Impute missing values with mean
    imputer = SimpleImputer(strategy='mean')
    df_imputed = pd.DataFrame(imputer.fit_transform(df), columns=df.columns)
    
    # Scale features
    scaler = StandardScaler()
    df_scaled = pd.DataFrame(scaler.fit_transform(df_imputed), columns=df.columns)
    
    return df_scaled

def save_data(df, output_path):
    """Save the processed data to an Excel file."""
    df.to_excel(output_path, index=False)

def main():
    import datetime
    input_file = 'input_data.csv'  # Replace with your input file path
    # Create a unique Excel filename for each run
    timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    output_file = f'processed_data_{timestamp}.xlsx'

    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found. Please provide the file in the current directory.")
        sys.exit(1)

    # Load data
    data = load_data(input_file)

    # Preprocess data
    processed_data = preprocess_data(data)

    # Save processed data
    save_data(processed_data, output_file)
    print(f"Data preprocessing complete. Processed data saved to {output_file}")

if __name__ == '__main__':
    main()
