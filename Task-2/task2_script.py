import pandas as pd
import matplotlib.pyplot as plt
from fpdf import FPDF
import numpy as np
from datetime import datetime
import os

# ============================================
# STEP 1: Create Sample Data
# ============================================
def create_sample_data():
    """Create a sample sales dataset for demonstration"""
    print("Creating sample data...")
    
    data = {
        'Date': pd.date_range(start='2024-01-01', periods=50, freq='D'),
        'Product': np.random.choice(['Laptop', 'Phone', 'Tablet', 'Headphones', 'Watch'], 50),
        'Sales': np.random.randint(1000, 10000, 50),
        'Quantity': np.random.randint(1, 20, 50),
        'Region': np.random.choice(['North', 'South', 'East', 'West'], 50),
        'Customer_Rating': np.random.uniform(3.5, 5.0, 50)
    }
    
    df = pd.DataFrame(data)
    df.to_csv('sales_data.csv', index=False)
    print("✓ Sample data created: sales_data.csv")
    return df

# ============================================
# STEP 2: Data Analysis Functions
# ============================================
def analyze_data(df):
    """Perform comprehensive data analysis"""
    print("\nAnalyzing data...")
    
    analysis = {
        'total_sales': df['Sales'].sum(),
        'avg_sales': df['Sales'].mean(),
        'total_quantity': df['Quantity'].sum(),
        'avg_rating': df['Customer_Rating'].mean(),
        'top_product': df.groupby('Product')['Sales'].sum().idxmax(),
        'top_region': df.groupby('Region')['Sales'].sum().idxmax(),
        'sales_by_product': df.groupby('Product')['Sales'].sum().to_dict(),
        'sales_by_region': df.groupby('Region')['Sales'].sum().to_dict(),
        'monthly_trend': df.groupby(df['Date'].dt.to_period('M'))['Sales'].sum().to_dict()
    }
    
    print("✓ Data analysis completed")
    return analysis

# ============================================
# STEP 3: Create Visualizations
# ============================================
def create_visualizations(df, analysis):
    """Generate charts for the report"""
    print("\nCreating visualizations...")
    
    # Set style
    plt.style.use('seaborn-v0_8-darkgrid')
    
    # 1. Sales by Product - Bar Chart
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    products = list(analysis['sales_by_product'].keys())
    sales = list(analysis['sales_by_product'].values())
    colors = plt.cm.viridis(np.linspace(0, 1, len(products)))
    
    bars = ax1.bar(products, sales, color=colors, edgecolor='black', linewidth=1.5)
    ax1.set_xlabel('Product', fontweight='bold', fontsize=12)
    ax1.set_ylabel('Total Sales ($)', fontweight='bold', fontsize=12)
    ax1.set_title('Total Sales by Product', fontweight='bold', fontsize=14, pad=20)
    ax1.tick_params(axis='x', rotation=45)
    ax1.grid(axis='y', alpha=0.3)
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'${height:,.0f}', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('chart1_sales_by_product.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 2. Sales by Region - Pie Chart
    fig2, ax2 = plt.subplots(figsize=(10, 8))
    regions = list(analysis['sales_by_region'].keys())
    region_sales = list(analysis['sales_by_region'].values())
    colors_pie = plt.cm.Paired(np.linspace(0, 1, len(regions)))
    
    wedges, texts, autotexts = ax2.pie(region_sales, labels=regions, autopct='%1.1f%%',
                                        colors=colors_pie, startangle=90, 
                                        explode=[0.05]*len(regions), shadow=True)
    ax2.set_title('Sales Distribution by Region', fontweight='bold', fontsize=14, pad=20)
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(11)
    
    for text in texts:
        text.set_fontsize(12)
        text.set_fontweight('bold')
    
    plt.tight_layout()
    plt.savefig('chart2_sales_by_region.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 3. Daily Sales Trend - Line Chart
    fig3, ax3 = plt.subplots(figsize=(12, 6))
    daily_sales = df.groupby('Date')['Sales'].sum()
    
    ax3.plot(daily_sales.index, daily_sales.values, marker='o', linewidth=2,
            markersize=4, color='#2E86AB', markerfacecolor='#A23B72')
    ax3.fill_between(daily_sales.index, daily_sales.values, alpha=0.3, color='#2E86AB')
    ax3.set_xlabel('Date', fontweight='bold', fontsize=12)
    ax3.set_ylabel('Daily Sales ($)', fontweight='bold', fontsize=12)
    ax3.set_title('Daily Sales Trend', fontweight='bold', fontsize=14, pad=20)
    ax3.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('chart3_daily_trend.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("✓ Visualizations created")
    print("  - chart1_sales_by_product.png")
    print("  - chart2_sales_by_region.png")
    print("  - chart3_daily_trend.png")

# ============================================
# STEP 4: Generate PDF Report
# ============================================
class PDFReport(FPDF):
    def header(self):
        """Add header to each page"""
        self.set_font('Arial', 'B', 16)
        self.set_fill_color(41, 128, 185)
        self.set_text_color(255, 255, 255)
        self.cell(0, 15, 'SALES ANALYSIS REPORT', 0, 1, 'C', fill=True)
        self.ln(5)
    
    def footer(self):
        """Add footer to each page"""
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')
    
    def chapter_title(self, title):
        """Add chapter title"""
        self.set_font('Arial', 'B', 14)
        self.set_fill_color(52, 152, 219)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, title, 0, 1, 'L', fill=True)
        self.ln(3)
    
    def chapter_body(self, body):
        """Add chapter body text"""
        self.set_font('Arial', '', 11)
        self.set_text_color(0, 0, 0)
        self.multi_cell(0, 6, body)
        self.ln()
    
    def add_metric_box(self, title, value, x, y, w=85):
        """Add a metric box"""
        self.set_xy(x, y)
        self.set_fill_color(236, 240, 241)
        self.set_draw_color(52, 152, 219)
        self.set_line_width(0.5)
        self.rect(x, y, w, 20, 'DF')
        
        self.set_xy(x, y + 3)
        self.set_font('Arial', 'B', 10)
        self.set_text_color(52, 73, 94)
        self.cell(w, 6, title, 0, 1, 'C')
        
        self.set_xy(x, y + 10)
        self.set_font('Arial', 'B', 12)
        self.set_text_color(41, 128, 185)
        self.cell(w, 6, value, 0, 1, 'C')

def generate_pdf_report(df, analysis):
    """Generate comprehensive PDF report"""
    print("\nGenerating PDF report...")
    
    pdf = PDFReport()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    # Page 1: Cover and Executive Summary
    pdf.add_page()
    
    # Report metadata
    pdf.set_font('Arial', 'I', 10)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 6, f'Generated on: {datetime.now().strftime("%B %d, %Y at %I:%M %p")}', 0, 1, 'R')
    pdf.ln(10)
    
    # Executive Summary
    pdf.chapter_title('EXECUTIVE SUMMARY')
    summary_text = f"""This automated report provides a comprehensive analysis of sales data covering {len(df)} transactions. 
The report includes key performance metrics, product performance analysis, regional sales distribution, 
and trend analysis to support data-driven decision making."""
    pdf.chapter_body(summary_text)
    
    # Key Metrics Section
    pdf.chapter_title('KEY PERFORMANCE METRICS')
    pdf.ln(5)
    
    # Metrics boxes in 2 columns
    y_pos = pdf.get_y()
    pdf.add_metric_box('Total Sales', f"${analysis['total_sales']:,.2f}", 15, y_pos)
    pdf.add_metric_box('Average Sales', f"${analysis['avg_sales']:,.2f}", 110, y_pos)
    
    y_pos += 25
    pdf.add_metric_box('Total Quantity Sold', f"{analysis['total_quantity']:,} units", 15, y_pos)
    pdf.add_metric_box('Avg Customer Rating', f"{analysis['avg_rating']:.2f} / 5.0", 110, y_pos)
    
    y_pos += 25
    pdf.add_metric_box('Top Product', analysis['top_product'], 15, y_pos)
    pdf.add_metric_box('Top Region', analysis['top_region'], 110, y_pos)
    
    pdf.set_y(y_pos + 30)
    
    # Detailed Analysis Section
    pdf.chapter_title('DETAILED ANALYSIS')
    
    # Product Performance
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'Product Performance:', 0, 1)
    pdf.set_font('Arial', '', 10)
    for product, sales in analysis['sales_by_product'].items():
        percentage = (sales / analysis['total_sales']) * 100
        pdf.cell(0, 6, f"  - {product}: ${sales:,.2f} ({percentage:.1f}% of total)", 0, 1)
    pdf.ln(3)
    
    # Regional Performance
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'Regional Performance:', 0, 1)
    pdf.set_font('Arial', '', 10)
    for region, sales in analysis['sales_by_region'].items():
        percentage = (sales / analysis['total_sales']) * 100
        pdf.cell(0, 6, f"  - {region} Region: ${sales:,.2f} ({percentage:.1f}% of total)", 0, 1)
    pdf.ln(5)
    
    # Page 2: Visualizations
    pdf.add_page()
    pdf.chapter_title('VISUAL ANALYTICS')
    
    # Chart 1: Sales by Product
    if os.path.exists('chart1_sales_by_product.png'):
        pdf.ln(3)
        pdf.set_font('Arial', 'B', 11)
        pdf.cell(0, 8, 'Figure 1: Total Sales by Product', 0, 1)
        pdf.image('chart1_sales_by_product.png', x=15, w=180)
        pdf.ln(5)
    
    # Page 3: More Visualizations
    pdf.add_page()
    
    # Chart 2: Sales by Region
    if os.path.exists('chart2_sales_by_region.png'):
        pdf.set_font('Arial', 'B', 11)
        pdf.cell(0, 8, 'Figure 2: Sales Distribution by Region', 0, 1)
        pdf.image('chart2_sales_by_region.png', x=15, w=180)
        pdf.ln(5)
    
    # Page 4: Trend Analysis
    pdf.add_page()
    
    # Chart 3: Daily Trend
    if os.path.exists('chart3_daily_trend.png'):
        pdf.set_font('Arial', 'B', 11)
        pdf.cell(0, 8, 'Figure 3: Daily Sales Trend', 0, 1)
        pdf.image('chart3_daily_trend.png', x=10, w=190)
    
    # Page 5: Insights and Recommendations
    pdf.add_page()
    pdf.chapter_title('KEY INSIGHTS & RECOMMENDATIONS')
    
    insights = f"""
1. Top Performing Product: {analysis['top_product']} is the best-selling product with the highest revenue contribution.

2. Regional Performance: {analysis['top_region']} region shows the strongest sales performance and may benefit from increased inventory allocation.

3. Customer Satisfaction: With an average rating of {analysis['avg_rating']:.2f}/5.0, customer satisfaction is {'excellent' if analysis['avg_rating'] >= 4.5 else 'good' if analysis['avg_rating'] >= 4.0 else 'satisfactory'}.

4. Sales Trends: The daily sales pattern shows variations that could be leveraged for strategic planning and inventory management.

RECOMMENDATIONS:
- Focus marketing efforts on top-performing products to maximize ROI
- Analyze underperforming regions for potential improvement opportunities
- Maintain inventory levels based on regional demand patterns
- Continue monitoring customer feedback to maintain high satisfaction levels
"""
    pdf.chapter_body(insights)
    
    # Save PDF
    filename = f'Sales_Report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf'
    pdf.output(filename)
    print(f"✓ PDF Report generated: {filename}")
    return filename

# ============================================
# MAIN EXECUTION
# ============================================
def main():
    print("="*60)
    print("AUTOMATED REPORT GENERATION SYSTEM")
    print("="*60)
    
    # Step 1: Load or create data
    if os.path.exists('sales_data.csv'):
        print("\nLoading existing data from sales_data.csv...")
        df = pd.read_csv('sales_data.csv')
        df['Date'] = pd.to_datetime(df['Date'])
    else:
        df = create_sample_data()
    
    print(f"\nData loaded: {len(df)} records")
    print("\nFirst few rows:")
    print(df.head())
    
    # Step 2: Analyze data
    analysis = analyze_data(df)
    
    # Step 3: Create visualizations
    create_visualizations(df, analysis)
    
    # Step 4: Generate PDF report
    report_filename = generate_pdf_report(df, analysis)
    
    # Summary
    print("\n" + "="*60)
    print("TASK COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\nDeliverables:")
    print(f"  ✓ Script: report_generator.py")
    print(f"  ✓ Data: sales_data.csv")
    print(f"  ✓ Report: {report_filename}")
    print(f"  ✓ Charts: 3 visualization files")
    print("\n" + "="*60)

if __name__ == "__main__":
    main()