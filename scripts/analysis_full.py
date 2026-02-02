"""
Stock Analysis Script - Nifty 50
Analyzes stock performance metrics including returns and volatility.
"""

import pandas as pd
import os
import sys


def analyze_stocks(data_path="data/processed_csv", output_dir="data"):
    """
    Analyze stock data and generate summary metrics.
    
    Args:
        data_path (str): Path to processed CSV files
        output_dir (str): Directory to save output files
    
    Returns:
        tuple: (summary_df, correlation_df)
    """
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Check if data path exists
    if not os.path.exists(data_path):
        print(f"Error: Data path '{data_path}' does not exist.")
        print("Please ensure processed CSV files are in the data/processed_csv directory.")
        return None, None
    
    # Initialize containers
    summary = []
    price_df = pd.DataFrame()
    
    # Process each CSV file
    try:
        files = [f for f in os.listdir(data_path) if f.endswith('.csv')]
        
        if not files:
            print(f"Warning: No CSV files found in '{data_path}'")
            return None, None
        
        for f in files:
            try:
                filepath = os.path.join(data_path, f)
                df = pd.read_csv(filepath)
                stock = f.replace(".csv", "")
                
                # Calculate metrics
                if len(df) > 1 and 'close' in df.columns and 'daily_return' in df.columns:
                    yearly_return = (df.iloc[-1]['close'] - df.iloc[0]['close']) / df.iloc[0]['close']
                    volatility = df['daily_return'].std()
                    
                    summary.append({
                        "stock": stock,
                        "yearly_return": yearly_return,
                        "volatility": volatility
                    })
                    
                    price_df[stock] = df['close']
                    print(f"✓ Processed: {stock}")
                else:
                    print(f"⚠ Skipped: {stock} (missing required columns or insufficient data)")
                    
            except Exception as e:
                print(f"✗ Error processing {f}: {str(e)}")
                continue
        
        # Create and save summary dataframe
        if summary:
            summary_df = pd.DataFrame(summary)
            summary_path = os.path.join(output_dir, "summary.csv")
            summary_df.to_csv(summary_path, index=False)
            print(f"\n✓ Summary saved to {summary_path}")
            
            # Create and save correlation matrix
            if not price_df.empty:
                corr = price_df.corr()
                corr_path = os.path.join(output_dir, "correlation.csv")
                corr.to_csv(corr_path)
                print(f"✓ Correlation matrix saved to {corr_path}")
                
                return summary_df, corr
            else:
                print("⚠ No price data to compute correlations")
                return summary_df, None
        else:
            print("✗ No valid stocks were processed")
            return None, None
            
    except Exception as e:
        print(f"✗ Error during analysis: {str(e)}")
        return None, None


if __name__ == "__main__":
    print("=" * 50)
    print("Nifty 50 Stock Analysis")
    print("=" * 50)
    
    summary_df, correlation_df = analyze_stocks()
    
    if summary_df is not None:
        print("\n" + "=" * 50)
        print("Analysis Complete!")
        print("=" * 50)
        print(f"\nProcessed {len(summary_df)} stocks")
        print("\nTop 5 Gainers:")
        print(summary_df.nlargest(5, 'yearly_return')[['stock', 'yearly_return']])
        print("\nTop 5 Most Volatile:")
        print(summary_df.nlargest(5, 'volatility')[['stock', 'volatility']])
    else:
        print("\n✗ Analysis failed. Please check the data directory.")
        sys.exit(1)
