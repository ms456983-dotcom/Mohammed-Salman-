"""
Streamlit Dashboard - Nifty 50 Stock Performance
Interactive visualization of stock analysis metrics
"""

import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os


def load_data():
    """Load summary and correlation data."""
    try:
        summary_path = "data/summary.csv"
        corr_path = "data/correlation.csv"
        
        if not os.path.exists(summary_path) or not os.path.exists(corr_path):
            return None, None
        
        df = pd.read_csv(summary_path)
        corr = pd.read_csv(corr_path, index_col=0)
        return df, corr
    except Exception as e:
        return None, None


def main():
    """Main dashboard application."""
    
    # Configure page
    st.set_page_config(
        page_title="Nifty 50 Dashboard",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Title and description
    st.title("📊 Nifty 50 Stock Performance Dashboard")
    st.markdown("---")
    
    # Load data
    df, corr = load_data()
    
    if df is None or corr is None:
        st.error("⚠️ Data not found! Please run the analysis script first.")
        st.info("Steps to generate data:")
        st.markdown("""
        1. Place processed CSV files in `data/processed_csv/`
        2. Run: `python scripts/analysis_full.py`
        3. This will generate the required data files
        """)
        return
    
    # Sidebar with metrics
    with st.sidebar:
        st.subheader("📈 Summary Metrics")
        st.metric("Total Stocks", len(df))
        st.metric("Avg Return", f"{df['yearly_return'].mean():.2%}")
        st.metric("Avg Volatility", f"{df['volatility'].mean():.4f}")
    
    # Top section - Gainers and Losers
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🚀 Top 10 Gainers")
        top_gainers = df.nlargest(10, 'yearly_return')[['stock', 'yearly_return']]
        st.dataframe(
            top_gainers.assign(**{'yearly_return': top_gainers['yearly_return'].apply(lambda x: f'{x:.2%}')}),
            use_container_width=True
        )
    
    with col2:
        st.subheader("📉 Top 10 Losers")
        top_losers = df.nsmallest(10, 'yearly_return')[['stock', 'yearly_return']]
        st.dataframe(
            top_losers.assign(**{'yearly_return': top_losers['yearly_return'].apply(lambda x: f'{x:.2%}')}),
            use_container_width=True
        )
    
    st.markdown("---")
    
    # Volatility Analysis
    st.subheader("⚡ Volatility Analysis")
    vol_data = df.nlargest(15, 'volatility').set_index('stock')['volatility']
    
    fig, ax = plt.subplots(figsize=(12, 6))
    vol_data.plot(kind='barh', ax=ax, color='steelblue')
    ax.set_xlabel('Volatility (Std Dev of Daily Returns)')
    ax.set_title('Top 15 Most Volatile Stocks')
    st.pyplot(fig)
    
    st.markdown("---")
    
    # Correlation Heatmap
    st.subheader("🔗 Stock Correlation Heatmap")
    fig, ax = plt.subplots(figsize=(12, 10))
    sns.heatmap(
        corr,
        cmap="coolwarm",
        center=0,
        square=True,
        ax=ax,
        cbar_kws={'label': 'Correlation Coefficient'},
        annot=False
    )
    ax.set_title('Stock Price Correlations - Nifty 50')
    st.pyplot(fig)
    
    st.markdown("---")
    
    # Additional Analytics
    st.subheader("📊 Additional Analytics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Highest Return", f"{df['yearly_return'].max():.2%}")
        st.metric("Lowest Return", f"{df['yearly_return'].min():.2%}")
    
    with col2:
        st.metric("Highest Volatility", f"{df['volatility'].max():.4f}")
        st.metric("Lowest Volatility", f"{df['volatility'].min():.4f}")
    
    # Data Explorer
    with st.expander("📋 View Full Data"):
        st.dataframe(
            df.assign(**{'yearly_return': df['yearly_return'].apply(lambda x: f'{x:.2%}')}),
            use_container_width=True
        )
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: gray; font-size: 12px;'>
    Data-Driven Stock Analysis Dashboard | Nifty 50 Index
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
