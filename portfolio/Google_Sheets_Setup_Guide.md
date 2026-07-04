# Portfolio Tracker Google Sheets Setup Guide

## Overview
This guide will help you set up a comprehensive portfolio tracking system in Google Sheets based on your requirements. The tracker includes account overview, asset allocation, SIP tracking, performance monitoring, and diversification analysis.

## Google Sheets Structure

### Sheet 1: Portfolio Overview
**Purpose**: Main dashboard showing total portfolio value and asset allocation (automatically aggregated from detail sheets)

**Key Sections**:
- **Account Summary**: Lists all asset classes with current values (auto-calculated)
- **Total Portfolio Value**: Sum of all investments (auto-calculated)
- **Asset Allocation**: Current vs target allocation percentages (auto-calculated)

**Key Features**:
- **Dynamic Updates**: Values automatically update when you modify detail sheets
- **Multi-Source Aggregation**: Pulls data from Stock Holdings, FD Details, and other sheets
- **Real-time Calculations**: No manual entry needed for current values

**Key Formulas** (Updated for Multi-Sheet Structure):
```
Indian Stocks Total: =SUMIF('Stock Holdings'!D:D,"Indian",'Stock Holdings'!F:F)
FD Total: =SUM('FD Details'!E:E)
Mutual Funds Total: =SUM('Mutual Fund Holdings'!F:F)
Total Portfolio Value: =SUM(B2:B11)
Current Allocation %: =B2/$B$12*100
Deviation from Target: =D2-C2
```

### Sheet 2: Stock Holdings
**Purpose**: Detailed tracking of individual stock investments

**Features**:
- Individual stock details with purchase dates and prices
- Current market values and gains/losses
- Exchange and category classification
- Automatic value calculations

**Key Information Tracked**:
- Stock symbol and company name
- Purchase date, quantity, and average price
- Current price and total value
- Gains/losses (absolute and percentage)
- Exchange (NSE/BSE) and category (Large Cap/Mid Cap/Small Cap)

### Sheet 3: FD Details
**Purpose**: Track all fixed deposits with maturity dates and interest calculations

**Features**:
- FD details with bank and interest rates
- Maturity tracking and interest calculations
- Current value including accrued interest
- Automatic maturity alerts

**Key Information Tracked**:
- Bank name and FD number
- Principal amount and interest rate
- Start date and maturity date
- Current value (principal + accrued interest)
- Days to maturity

### Sheet 4: Mutual Fund Holdings
**Purpose**: Detailed mutual fund portfolio tracking

**Features**:
- Individual fund NAV and unit tracking
- SIP linkage and performance metrics
- Category-wise classification
- Expense ratio tracking

### Sheet 5: SIP Tracking
**Purpose**: Monitor ongoing systematic investment plans

**Features**:
- Monthly SIP amounts and frequencies
- Next due dates
- Asset class categorization
- Status tracking (Active/Paused/Stopped)

**Key Formulas**:
```
Next Due Date: =DATE(YEAR(D2),MONTH(D2)+1,DAY(D2))
Annual SIP Amount: =B2*12 (for monthly SIPs)
```

### Sheet 6: Performance Tracking
**Purpose**: Track portfolio performance over time with benchmark comparisons

**Metrics Tracked**:
- Monthly, Quarterly, and Yearly returns
- Benchmark comparisons (Nifty 50, S&P 500)
- Portfolio value progression

**Key Formulas**:
```
Monthly Return %: =(B3-B2)/B2*100
Quarterly Return %: =(B4-B1)/B1*100
Yearly Return %: =(CURRENT_VALUE-YEAR_START_VALUE)/YEAR_START_VALUE*100
```

### Sheet 7: Asset Details
**Purpose**: Detailed breakdown of individual investments

**Information Tracked**:
- Specific stocks, funds, and investments
- Purchase vs current prices
- Quantity holdings
- Individual gains/losses

**Key Formulas**:
```
Current Value: =C2*D2
Gain/Loss Amount: =E2-(C2*B2)
Gain/Loss %: =F2/(C2*B2)*100
```

### Sheet 8: Diversification Analysis
**Purpose**: Analyze portfolio concentration and diversification

**Analysis Includes**:
- Current vs target allocation comparison
- Risk level assessment
- Concentration status indicators

**Risk Levels**:
- **Well Diversified**: Within 2% of target allocation
- **Moderate**: 2-5% deviation from target
- **Concentrated**: >5% deviation from target

## Setup Instructions

### Step 1: Create New Google Sheet
1. Go to [Google Sheets](https://sheets.google.com)
2. Create a new blank spreadsheet
3. Name it "Portfolio Tracker"

### Step 2: Create Individual Sheets
1. In your new Google Sheet, create 8 separate sheets by clicking the "+" button at the bottom
2. Rename the sheets to:
   - **Portfolio Overview** (rename Sheet1)
   - **Stock Holdings**
   - **FD Details**
   - **Mutual Fund Holdings**
   - **SIP Tracking**
   - **Performance Tracking** 
   - **Asset Details**
   - **Diversification Analysis**

### Step 3: Set Up Each Sheet with Sample Data

#### Portfolio Overview Sheet (Updated for Multi-Sheet Structure)
Copy and paste this data into your Portfolio Overview sheet:

| Asset Class | Current Value (₹) | Target Allocation (%) | Current Allocation (%) | Deviation (%) | Original Invested (₹) | Total Return (%) | Maturity Date |
|-------------|------------------|---------------------|---------------------|---------------|---------------------|------------------|---------------|
| Indian Stocks | =SUMIF('Stock Holdings'!D:D,"Indian",'Stock Holdings'!F:F) | 40 | =B2/B$12*100 | =D2-C2 | =SUMIF('Stock Holdings'!D:D,"Indian",'Stock Holdings'!G:G) | =(B2-F2)/F2*100 | N/A |
| Foreign Stocks | =SUMIF('Stock Holdings'!D:D,"Foreign",'Stock Holdings'!F:F) | 15 | =B3/B$12*100 | =D3-C3 | =SUMIF('Stock Holdings'!D:D,"Foreign",'Stock Holdings'!G:G) | =(B3-F3)/F3*100 | N/A |
| Mutual Funds | =SUM('Mutual Fund Holdings'!F:F) | 25 | =B4/B$12*100 | =D4-C4 | =SUM('Mutual Fund Holdings'!G:G) | =(B4-F4)/F4*100 | N/A |
| Bonds | 100000 | 10 | =B5/B$12*100 | =D5-C5 | 95000 | =(B5-F5)/F5*100 | 3/15/2028 |
| Cash | 150000 | 5 | =B6/B$12*100 | =D6-C6 | 150000 | =(B6-F6)/F6*100 | N/A |
| FD | =SUM('FD Details'!E:E) | 3 | =B7/B$12*100 | =D7-C7 | =SUM('FD Details'!C:C) | =(B7-F7)/F7*100 | =MIN('FD Details'!F:F) |
| Gold | 50000 | 5 | =B8/B$12*100 | =D8-C8 | 45000 | =(B8-F8)/F8*100 | N/A |
| Crypto | 20000 | 2 | =B9/B$12*100 | =D9-C9 | 25000 | =(B9-F9)/F9*100 | N/A |
| NPS | 0 | 10 | =B10/B$12*100 | =D10-C10 | 0 | =IF(F10=0,0,(B10-F10)/F10*100) | 12/31/2058 |
| Real Estate | 0 | 15 | =B11/B$12*100 | =D11-C11 | 0 | =IF(F11=0,0,(B11-F11)/F11*100) | N/A |
| **TOTAL** | =SUM(B2:B11) | 100% | =SUM(D2:D11) | =SUM(E2:E11) | =SUM(F2:F11) | =(B12-F12)/F12*100 | |

**Key Improvements in This Structure:**

**Dynamic Current Values (Column B):**
- **Indian Stocks**: `=SUMIF('Stock Holdings'!D:D,"Indian",'Stock Holdings'!F:F)` - Sums all Indian stock values
- **Foreign Stocks**: `=SUMIF('Stock Holdings'!D:D,"Foreign",'Stock Holdings'!F:F)` - Sums all foreign stock values  
- **Mutual Funds**: `=SUM('Mutual Fund Holdings'!F:F)` - Sums all MF current values
- **FD**: `=SUM('FD Details'!E:E)` - Sums all FD current values

**Dynamic Original Invested (Column F):**
- **Stocks**: `=SUMIF('Stock Holdings'!D:D,"Indian",'Stock Holdings'!G:G)` - Sums original investment by category
- **FD**: `=SUM('FD Details'!C:C)` - Sums all FD principal amounts

**Dynamic Maturity Dates (Column H):**
- **FD**: `=MIN('FD Details'!F:F)` - Shows earliest FD maturity date

**Benefits of This Approach:**
1. **No Manual Updates**: Portfolio Overview updates automatically when you change individual holdings
2. **Detailed Tracking**: Maintain granular records in separate sheets
3. **Easy Maintenance**: Update individual stocks/FDs without touching the overview
4. **Accurate Aggregation**: Formulas ensure correct totals and percentages
5. **Category Flexibility**: Easy to add new categories or reclassify investments

#### Stock Holdings Sheet
Copy and paste this data into your Stock Holdings sheet:

| Symbol | Company Name | Quantity | Category | Exchange | Current Value (₹) | Original Invested (₹) | Purchase Date | Avg Price (₹) | Current Price (₹) | Gain/Loss (₹) | Gain/Loss (%) |
|--------|-------------|----------|----------|----------|------------------|---------------------|---------------|---------------|------------------|---------------|---------------|
| RELIANCE | Reliance Industries | 100 | Indian | NSE | =C2*J2 | =C2*I2 | 15-Jan-2024 | 2400 | 2850 | =F2-G2 | =K2/G2*100 |
| TCS | Tata Consultancy Services | 50 | Indian | NSE | =C3*J3 | =C3*I3 | 20-Feb-2024 | 3200 | 4100 | =F3-G3 | =K3/G3*100 |
| INFY | Infosys Limited | 75 | Indian | NSE | =C4*J4 | =C4*I4 | 10-Mar-2024 | 1500 | 1750 | =F4-G4 | =K4/G4*100 |
| HDFC | HDFC Bank | 200 | Indian | NSE | =C5*J5 | =C5*I5 | 05-Apr-2024 | 1650 | 1800 | =F5-G5 | =K5/G5*100 |
| AAPL | Apple Inc | 5 | Foreign | NASDAQ | =C6*J6 | =C6*I6 | 12-May-2024 | 12000 | 14500 | =F6-G6 | =K6/G6*100 |
| MSFT | Microsoft Corp | 3 | Foreign | NASDAQ | =C7*J7 | =C7*I7 | 18-Jun-2024 | 20000 | 25000 | =F7-G7 | =K7/G7*100 |
| GOOGL | Alphabet Inc | 2 | Foreign | NASDAQ | =C8*J8 | =C8*I8 | 25-Jul-2024 | 11000 | 13200 | =F8-G8 | =K8/G8*100 |
| TSLA | Tesla Inc | 1 | Foreign | NASDAQ | =C9*J9 | =C9*I9 | 30-Aug-2024 | 18000 | 22000 | =F9-G9 | =K9/G9*100 |

**Key Features of Stock Holdings Sheet:**

**Column Explanations:**
- **Symbol**: Stock ticker symbol
- **Company Name**: Full company name
- **Quantity**: Number of shares owned
- **Category**: "Indian" or "Foreign" (used by Portfolio Overview for SUMIF)
- **Exchange**: NSE, BSE, NASDAQ, NYSE, etc.
- **Current Value**: Auto-calculated (Quantity × Current Price)
- **Original Invested**: Auto-calculated (Quantity × Average Purchase Price)
- **Purchase Date**: When you bought the stock (for tracking holding period)
- **Avg Price**: Your average purchase price per share
- **Current Price**: Latest market price (update regularly)
- **Gain/Loss**: Absolute profit/loss in rupees
- **Gain/Loss %**: Percentage return on investment

**Formula Details:**
- **Current Value (F)**: `=C2*J2` (Quantity × Current Price)
- **Original Invested (G)**: `=C2*I2` (Quantity × Average Price)
- **Gain/Loss (K)**: `=F2-G2` (Current Value - Original Invested)
- **Gain/Loss % (L)**: `=K2/G2*100` (Gain/Loss ÷ Original Invested × 100)

**Benefits:**
1. **Portfolio Overview Integration**: Automatically feeds into overview using Category column
2. **Individual Tracking**: Detailed performance of each stock
3. **Easy Updates**: Just update Current Price column for all calculations
4. **Category Flexibility**: Easy to reclassify stocks or add new categories
5. **Holding Period Tracking**: Purchase dates for tax and analysis purposes

#### FD Details Sheet
Copy and paste this data into your FD Details sheet:

| FD Number | Bank Name | Principal (₹) | Interest Rate (%) | Current Value (₹) | Maturity Date | Start Date | Term (Months) | Accrued Interest (₹) | Days to Maturity |
|-----------|-----------|---------------|------------------|------------------|---------------|------------|---------------|---------------------|------------------|
| FD001 | HDFC Bank | 100000 | 6.5 | =C2+(C2*D2/100*(TODAY()-G2)/365) | 15-Dec-2025 | 15-Dec-2024 | 12 | =E2-C2 | =F2-TODAY() |
| FD002 | ICICI Bank | 200000 | 7.0 | =C3+(C3*D3/100*(TODAY()-G3)/365) | 20-Mar-2026 | 20-Mar-2025 | 12 | =E3-C3 | =F3-TODAY() |
| FD003 | SBI | 150000 | 6.8 | =C4+(C4*D4/100*(TODAY()-G4)/365) | 10-Aug-2025 | 10-Aug-2024 | 12 | =E4-C4 | =F4-TODAY() |
| FD004 | Axis Bank | 75000 | 7.2 | =C5+(C5*D5/100*(TODAY()-G5)/365) | 05-Nov-2026 | 05-Nov-2025 | 12 | =E5-C5 | =F5-TODAY() |

**Key Features of FD Details Sheet:**

**Column Explanations:**
- **FD Number**: Your reference number for the FD
- **Bank Name**: Name of the bank where FD is held
- **Principal**: Original amount invested
- **Interest Rate**: Annual interest rate percentage
- **Current Value**: Auto-calculated including accrued interest
- **Maturity Date**: When the FD matures
- **Start Date**: When you opened the FD
- **Term**: Duration in months
- **Accrued Interest**: Interest earned till date
- **Days to Maturity**: Countdown to maturity

**Formula Details:**
- **Current Value (E)**: `=C2+(C2*D2/100*(TODAY()-G2)/365)` (Principal + Accrued Interest)
- **Accrued Interest (I)**: `=E2-C2` (Current Value - Principal)
- **Days to Maturity (J)**: `=F2-TODAY()` (Maturity Date - Today)

**Advanced Features:**
- **Auto-Interest Calculation**: Calculates daily accrued interest
- **Maturity Tracking**: Shows days remaining for each FD
- **Portfolio Integration**: Current values automatically feed into Portfolio Overview
- **Planning Tool**: Helps plan reinvestment strategies

**Benefits:**
1. **Real-time Valuations**: Current value updates daily with accrued interest
2. **Maturity Planning**: Clear visibility of when FDs mature
3. **Portfolio Integration**: Seamlessly integrates with Portfolio Overview
4. **Performance Tracking**: Monitor which banks offer better returns
5. **Tax Planning**: Track interest income for tax purposes

#### Mutual Fund Holdings Sheet
Copy and paste this data into your Mutual Fund Holdings sheet:

| Fund Name | Fund House | Category | Units | NAV | Current Value (₹) | Original Invested (₹) | SIP Amount (₹) | Expense Ratio (%) | Purchase Date | Gain/Loss (₹) | Gain/Loss (%) |
|-----------|------------|----------|-------|-----|------------------|---------------------|----------------|------------------|---------------|---------------|---------------|
| Nifty 50 Index Fund | HDFC MF | Large Cap | 1000 | 150.50 | =D2*E2 | 125000 | 10000 | 0.30 | 01-Jan-2024 | =F2-G2 | =K2/G2*100 |
| US Total Market Fund | Motilal Oswal | International | 500 | 25.75 | =D3*E3 | 10000 | 5000 | 0.80 | 01-Mar-2024 | =F3-G3 | =K3/G3*100 |
| Corporate Bond Fund | ICICI Pru | Debt | 750 | 18.25 | =D4*E4 | 12000 | 3000 | 0.45 | 01-Feb-2024 | =F4-G4 | =K4/G4*100 |
| Small Cap Fund | Axis MF | Small Cap | 300 | 45.80 | =D5*E5 | 11000 | 0 | 1.25 | 15-Apr-2024 | =F5-G5 | =K5/G5*100 |

**Key Features of Mutual Fund Holdings Sheet:**

**Column Explanations:**
- **Fund Name**: Name of the mutual fund scheme
- **Fund House**: AMC managing the fund
- **Category**: Large Cap, Mid Cap, Small Cap, Debt, International, etc.
- **Units**: Number of units owned
- **NAV**: Current Net Asset Value per unit
- **Current Value**: Auto-calculated (Units × NAV)
- **Original Invested**: Total amount invested (including all SIPs)
- **SIP Amount**: Monthly SIP amount (0 if one-time investment)
- **Expense Ratio**: Annual fund management fee
- **Purchase Date**: When you first invested
- **Gain/Loss**: Absolute profit/loss in rupees
- **Gain/Loss %**: Percentage return on investment

**Formula Details:**
- **Current Value (F)**: `=D2*E2` (Units × NAV)
- **Gain/Loss (K)**: `=F2-G2` (Current Value - Original Invested)
- **Gain/Loss % (L)**: `=K2/G2*100` (Gain/Loss ÷ Original Invested × 100)

**Benefits:**
1. **NAV Tracking**: Easy to update current values by changing NAV
2. **SIP Integration**: Links with SIP tracking for complete picture
3. **Category Analysis**: Performance comparison across fund categories
4. **Cost Monitoring**: Track expense ratios and their impact
5. **Portfolio Integration**: Feeds automatically into Portfolio Overview

#### SIP Tracking Sheet
| SIP Name | Amount (₹) | Frequency | Start Date | Asset Class | Account | Status | Next Due Date |
|----------|------------|-----------|------------|-------------|---------|--------|---------------|
| Nifty 50 Index Fund | 10000 | Monthly | 1/1/2024 | Mutual Funds | HDFC MF | Active | =DATE(YEAR(D2),MONTH(D2)+1,DAY(D2)) |
| US Total Market | 5000 | Monthly | 3/1/2024 | Foreign Stocks | Vested | Active | =DATE(YEAR(D3),MONTH(D3)+1,DAY(D3)) |
| Corporate Bond Fund | 3000 | Monthly | 2/1/2024 | Bonds | ICICI Pru MF | Active | =DATE(YEAR(D4),MONTH(D4)+1,DAY(D4)) |
| Gold ETF | 2000 | Monthly | 4/1/2024 | Gold | Zerodha | Active | =DATE(YEAR(D5),MONTH(D5)+1,DAY(D5)) |

#### Performance Tracking Sheet
| Date | Total Portfolio Value (₹) | Monthly Return (%) | Quarterly Return (%) | Yearly Return (%) | Nifty 50 Return (%) | S&P 500 Return (%) |
|------|--------------------------|-------------------|-------------------|------------------|-------------------|------------------|
| 1/31/2025 | 1350000 | | | | 8.2 | 12.5 |
| 2/28/2025 | 1375000 | =(B3-B2)/B2*100 | | | 9.1 | 13.2 |
| 3/31/2025 | 1420000 | =(B4-B3)/B3*100 | =(B4-B2)/B2*100 | | 11.5 | 15.8 |
| 4/30/2025 | 1400000 | =(B5-B4)/B4*100 | | | 10.5 | 14.2 |
| 5/31/2025 | 1450000 | =(B6-B5)/B5*100 | =(B6-B3)/B3*100 | | 12.1 | 16.8 |
| 6/30/2025 | 1480000 | =(B7-B6)/B6*100 | =(B7-B4)/B4*100 | | 13.5 | 18.2 |
| 7/31/2025 | 1520000 | =(B8-B7)/B7*100 | | | 14.8 | 19.5 |
| 8/31/2025 | 1550000 | =(B9-B8)/B8*100 | =(B9-B6)/B6*100 | | 15.2 | 20.1 |
| 9/30/2025 | 1580000 | =(B10-B9)/B9*100 | =(B10-B7)/B7*100 | | 16.3 | 21.4 |
| 10/31/2025 | 1600000 | =(B11-B10)/B10*100 | | | 17.1 | 22.8 |
| 11/30/2025 | 1630000 | =(B12-B11)/B11*100 | =(B12-B9)/B9*100 | | 18.5 | 24.2 |
| 12/31/2025 | 1650000 | =(B13-B12)/B12*100 | =(B13-B10)/B10*100 | =(B13-B2)/B2*100 | 19.8 | 25.6 |
| 1/31/2026 | 1680000 | =(B14-B13)/B13*100 | | =(B14-B3)/B3*100 | 20.5 | 26.8 |
| 2/28/2026 | 1720000 | =(B15-B14)/B14*100 | =(B15-B12)/B12*100 | =(B15-B4)/B4*100 | 21.2 | 28.1 |

**Yearly Return Calculation Logic:**
- **First Year (2025)**: Calculate in December row using: `=(B13-B2)/B2*100` (Dec 2025 vs Jan 2025)
- **Second Year (2026)**: Calculate each month vs same month previous year:
  - Jan 2026: `=(B14-B3)/B3*100` (Jan 2026 vs Feb 2025, or use row 2 if you have Jan 2025 data)
  - Feb 2026: `=(B15-B4)/B4*100` (Feb 2026 vs Mar 2025, or adjust to proper Feb comparison)

**Proper Yearly Return Setup:**
For accurate yearly returns, you need to compare the same month from different years:
- Jan 2026 vs Jan 2025
- Feb 2026 vs Feb 2025
- etc.

**Important Note About Formulas:**
When copying formulas from this table into Google Sheets, make sure to:
1. **Enter formulas manually** rather than copy-pasting the entire table
2. **Start with the `=` sign** - Google Sheets needs this to recognize it as a formula
3. **Verify cell references** - The row numbers in the formulas should match your actual data rows

**Correct Formula Entry Process:**
- Click on cell C6 (May's Monthly Return)
- Type: `=(B6-B5)/B5*100`
- Press Enter
- The result should show as a percentage (e.g., 3.57%)

**If the formula isn't working:**
- Check that B5 and B6 contain numeric values (not text)
- Make sure there are no extra spaces in the formula
- Verify the cell references match your actual row numbers

**Key Points for Performance Tracking:**
- **Monthly Return**: Compares current month to previous month
- **Quarterly Return**: Compares current month to 3 months ago (every 3rd row)
- **Yearly Return**: Compares current month to same month from previous year (12 months ago)
- **Benchmark Returns**: Manually update from market data sources

**Formula Logic:**
- **Monthly**: Always current month vs previous month: `=(B_current-B_previous)/B_previous*100`
- **Quarterly**: Every 3rd month vs 3 months ago: `=(B_current-B_3months_ago)/B_3months_ago*100`
- **Yearly**: Same month from different years: `=(B_current_year-B_same_month_previous_year)/B_same_month_previous_year*100`

**Yearly Return Examples:**
- Dec 2025: `=(B13-B2)/B2*100` (Full year comparison if B2 is Jan 2025)
- Jan 2026: `=(B14-B2)/B2*100` (Jan 2026 vs Jan 2025)
- Feb 2026: `=(B15-B3)/B3*100` (Feb 2026 vs Feb 2025)

**Important**: Yearly returns only make sense after you have 12+ months of data!

**Formula Logic:**
- Row 2 (Feb): Monthly = (Feb value - Jan value) / Jan value × 100
- Row 3 (Mar): Monthly = (Mar value - Feb value) / Feb value × 100
- Row 3 (Mar): Quarterly = (Mar value - Jan value) / Jan value × 100 (3-month period)
- Row 4 (Apr): Monthly = (Apr value - Mar value) / Mar value × 100
- Row 5 (May): Monthly = (May value - Apr value) / Apr value × 100
- Row 5 (May): Quarterly = (May value - Feb value) / Feb value × 100 (3-month period)

#### Asset Details Sheet
| Asset Class | Specific Investment | Quantity | Purchase Price | Current Price | Current Value (₹) | Gain/Loss (₹) | Gain/Loss (%) |
|-------------|-------------------|----------|---------------|---------------|------------------|---------------|---------------|
| Indian Stocks | Reliance Industries | 100 | 2400 | 2850 | =C2*E2 | =F2-(C2*D2) | =G2/(C2*D2)*100 |
| Indian Stocks | TCS | 50 | 3200 | 4100 | =C3*E3 | =F3-(C3*D3) | =G3/(C3*D3)*100 |
| Foreign Stocks | Apple Inc | 5 | 150 | 180 | =C4*E4 | =F4-(C4*D4) | =G4/(C4*D4)*100 |
| Foreign Stocks | Microsoft | 3 | 250 | 320 | =C5*E5 | =F5-(C5*D5) | =G5/(C5*D5)*100 |

#### Diversification Analysis Sheet
| Asset Class | Current Allocation (%) | Target Allocation (%) | Deviation (%) | Risk Level | Concentration Status |
|-------------|----------------------|---------------------|---------------|------------|-------------------|
| Indian Stocks | 35.7 | 40 | =ABS(B2-C2) | High | =IF(D2<=2,"Well Diversified",IF(D2<=5,"Moderate","Concentrated")) |
| Foreign Stocks | 14.3 | 15 | =ABS(B3-C3) | High | =IF(D3<=2,"Well Diversified",IF(D3<=5,"Moderate","Concentrated")) |
| Mutual Funds | 21.4 | 25 | =ABS(B4-C4) | Medium | =IF(D4<=2,"Well Diversified",IF(D4<=5,"Moderate","Concentrated")) |
| Bonds | 7.1 | 10 | =ABS(B5-C5) | Low | =IF(D5<=2,"Well Diversified",IF(D5<=5,"Moderate","Concentrated")) |

**Note**: For the Current Allocation % column, you'll need to link these to your Portfolio Overview sheet once it's set up. Use formulas like `='Portfolio Overview'!D2` to reference the allocation percentages.

### Step 4: Set Up Formulas (Updated for Multi-Sheet Structure)

#### Portfolio Overview Sheet (Dynamic Formulas)
```
// Asset class totals (automatically calculated from detail sheets)
Cell B2: =SUMIF('Stock Holdings'!D:D,"Indian",'Stock Holdings'!F:F)  // Indian Stocks
Cell B3: =SUMIF('Stock Holdings'!D:D,"Foreign",'Stock Holdings'!F:F)  // Foreign Stocks
Cell B4: =SUM('Mutual Fund Holdings'!F:F)  // Mutual Funds Total
Cell B7: =SUM('FD Details'!E:E)  // FD Total
Cell B12: =SUM(B2:B11)  // Total Portfolio Value

// Allocation and deviation calculations
Cell D2: =B2/$B$12*100  // Current Allocation %
Cell E2: =D2-C2         // Deviation from Target

// Original invested amounts (automatically calculated)
Cell F2: =SUMIF('Stock Holdings'!D:D,"Indian",'Stock Holdings'!G:G)  // Indian Stocks Original
Cell F3: =SUMIF('Stock Holdings'!D:D,"Foreign",'Stock Holdings'!G:G)  // Foreign Stocks Original
Cell F4: =SUM('Mutual Fund Holdings'!G:G)  // Mutual Funds Original
Cell F7: =SUM('FD Details'!C:C)  // FD Principal Total
```

#### Stock Holdings Sheet
```
Cell F2: =C2*J2  // Current Value (Quantity × Current Price)
Cell G2: =C2*I2  // Original Invested (Quantity × Avg Price)
Cell K2: =F2-G2  // Gain/Loss Amount
Cell L2: =K2/G2*100  // Gain/Loss Percentage
```

#### FD Details Sheet
```
Cell E2: =C2+(C2*D2/100*(TODAY()-G2)/365)  // Current Value with Accrued Interest
Cell I2: =E2-C2  // Accrued Interest
Cell J2: =F2-TODAY()  // Days to Maturity
```

#### Mutual Fund Holdings Sheet
```
Cell F2: =D2*E2  // Current Value (Units × NAV)
Cell K2: =F2-G2  // Gain/Loss Amount
Cell L2: =K2/G2*100  // Gain/Loss Percentage
```

#### SIP Tracking Sheet
```
Cell H2: =DATE(YEAR(D2),MONTH(D2)+1,DAY(D2))  // Next Due Date
Cell I2: =B2*12  // Annual SIP Amount (for monthly)
```

#### Performance Tracking Sheet
```
Cell C3: =(B3-B2)/B2*100  // Monthly Return (Feb vs Jan)
Cell C4: =(B4-B3)/B3*100  // Monthly Return (Mar vs Feb)
Cell D4: =(B4-B2)/B2*100  // Quarterly Return (Mar vs Jan - 3 months)
Cell D6: =(B6-B3)/B3*100  // Quarterly Return (May vs Feb - 3 months)

// For yearly returns, you'll need to reference the same month from previous year
// Example: Cell E14: =(B14-B2)/B2*100  // If B2 is Jan 2025 and B14 is Jan 2026
```

### Step 5: Create Charts

#### Asset Allocation Pie Chart
1. Select data range from Portfolio Overview (A1:B11)
2. Insert > Chart > Pie Chart
3. Customize colors and labels
4. Title: "Current Asset Allocation"

#### Performance Line Chart
1. Select date and portfolio value columns from Performance Tracking
2. Insert > Chart > Line Chart
3. Add benchmark data as additional series
4. Title: "Portfolio Performance vs Benchmarks"

### Step 6: Conditional Formatting

#### Diversification Analysis
- **Green**: Well diversified (deviation ≤ 2%)
- **Yellow**: Moderate (deviation 2-5%)
- **Red**: Concentrated (deviation > 5%)

```
Conditional Formatting Rules:
- If E2 ≤ 2: Green background
- If E2 > 2 AND E2 ≤ 5: Yellow background  
- If E2 > 5: Red background
```

## Benefits of the Multi-Sheet Approach

### Why This Structure is Better:

**1. Separation of Concerns**
- **Portfolio Overview**: High-level dashboard view
- **Detail Sheets**: Granular transaction and holding data
- **Clean Organization**: Each sheet has a specific purpose

**2. Automated Calculations**
- **No Manual Aggregation**: Portfolio Overview updates automatically
- **Real-time Totals**: Change one stock price, see portfolio impact immediately
- **Error Reduction**: No risk of manual calculation mistakes

**3. Easy Maintenance**
- **Independent Updates**: Modify stocks without touching overview
- **Scalable**: Add unlimited stocks/FDs without changing formulas
- **Flexible Categorization**: Easily reclassify investments

**4. Enhanced Analysis**
- **Detailed Performance**: Track individual investment performance
- **Category Insights**: Compare performance across asset classes
- **Historical Tracking**: Maintain purchase dates and price history

### Daily/Weekly Update Workflow:

**For Stock Price Updates:**
1. Go to **Stock Holdings** sheet
2. Update **Current Price** column (Column J)
3. **Portfolio Overview** automatically updates totals and allocations

**For New Stock Purchases:**
1. Add new row in **Stock Holdings** sheet
2. Enter: Symbol, Company, Quantity, Category, Exchange, Purchase Date, Avg Price, Current Price
3. Formulas auto-calculate Current Value, Original Invested, Gains/Losses
4. **Portfolio Overview** automatically includes new stock in totals

**For FD Management:**
1. **FD Details** sheet auto-calculates daily accrued interest
2. Check **Days to Maturity** column for upcoming maturities
3. Add new FDs by creating new rows with all details
4. **Portfolio Overview** automatically updates FD totals

**For Mutual Fund Updates:**
1. Go to **Mutual Fund Holdings** sheet
2. Update **NAV** column (Column E) with latest NAV
3. For new SIP purchases, update **Units** column
4. **Portfolio Overview** automatically updates MF totals

## Data Entry Guidelines

### Regular Updates (Monthly) - Updated Workflow
1. **Stock Holdings**: Update current prices (Column J) - Portfolio Overview auto-updates
2. **FD Details**: Check maturity dates and add new FDs - Values auto-calculate with daily interest
3. **Mutual Fund Holdings**: Update NAVs (Column E) and units for new SIP purchases
4. **Performance Tracking**: Add new month's data using updated Portfolio Overview totals
5. **SIP Tracking**: Update next due dates and amounts

**Key Advantage**: You only update source data in detail sheets. Portfolio Overview, allocations, and totals update automatically!

### Quarterly Reviews
1. Review target allocations
2. Analyze diversification status
3. Compare performance against benchmarks
4. Adjust SIP amounts if needed

## Integration with Zerodha (Optional)
If you want to automate data fetching from your Zerodha account, you can use the Python scripts in the `mf_analyze` folder to:
- Fetch current holdings
- Get latest prices
- Update portfolio values automatically
- Export data to Google Sheets via API

## Benchmark Data Sources
- **Nifty 50**: Use NSE historical data or financial websites
- **S&P 500**: Use Yahoo Finance or similar sources
- **Gold Prices**: Use commodity tracking websites
- **Currency Rates**: For foreign investments

## Troubleshooting Multi-Sheet Formulas

### Common Issues and Solutions:

**1. #REF! Error in Portfolio Overview**
- **Cause**: Sheet names don't match exactly
- **Solution**: Check sheet names match exactly: 'Stock Holdings', 'FD Details', 'Mutual Fund Holdings'
- **Fix**: Use exactly these names or update formulas to match your sheet names

**2. SUMIF Not Working**
- **Cause**: Category column in Stock Holdings doesn't match criteria
- **Solution**: Ensure Category column (Column D) uses exactly "Indian" or "Foreign"
- **Fix**: Check for extra spaces or different case (indian vs Indian)

**3. Zero Values in Portfolio Overview**
- **Cause**: Detail sheets are empty or formulas point to wrong columns
- **Solution**: Verify data exists in detail sheets and column references are correct
- **Fix**: Stock Holdings Current Value should be in Column F, Original Invested in Column G

**4. FD Interest Not Calculating**
- **Cause**: Date format issues or missing TODAY() function
- **Solution**: Ensure dates are in proper date format (not text)
- **Fix**: Format Start Date and Maturity Date columns as Date

**5. Circular Reference Warnings**
- **Cause**: Formula refers to its own cell
- **Solution**: Check formulas don't reference themselves
- **Fix**: Ensure SUMIF formulas in Portfolio Overview don't include the Portfolio Overview sheet

### Formula Verification Checklist:

**Portfolio Overview Sheet:**
- [ ] B2: `=SUMIF('Stock Holdings'!D:D,"Indian",'Stock Holdings'!F:F)`
- [ ] B3: `=SUMIF('Stock Holdings'!D:D,"Foreign",'Stock Holdings'!F:F)`
- [ ] B4: `=SUM('Mutual Fund Holdings'!F:F)`
- [ ] B7: `=SUM('FD Details'!E:E)`
- [ ] F2: `=SUMIF('Stock Holdings'!D:D,"Indian",'Stock Holdings'!G:G)`

**Stock Holdings Sheet:**
- [ ] Current Value (F): `=C2*J2` (Quantity × Current Price)
- [ ] Original Invested (G): `=C2*I2` (Quantity × Avg Price)
- [ ] Category (D): Must be exactly "Indian" or "Foreign"

**FD Details Sheet:**
- [ ] Current Value (E): `=C2+(C2*D2/100*(TODAY()-G2)/365)`
- [ ] Start Date (G): Proper date format
- [ ] Interest Rate (D): Percentage format

## Tips for Maintenance
1. Set calendar reminders for monthly updates
2. Use data validation to prevent input errors
3. Create backup copies regularly
4. Consider using Google Sheets API for automation
5. Share with financial advisor if needed (with appropriate permissions)

## Advanced Features to Add Later
1. **Goal Tracking**: Add retirement/goal-based calculations
2. **Tax Optimization**: Track tax-saving investments
3. **Rebalancing Alerts**: Automated alerts when allocation drifts
4. **Expense Tracking**: Include trading fees and expenses
5. **Multiple Scenarios**: What-if analysis for different market conditions

## Security Considerations
- Keep the sheet private or share only with trusted individuals
- Consider using a separate Google account for financial data
- Regularly review sharing permissions
- Don't include sensitive information like account numbers

This comprehensive setup will give you a powerful tool to track, analyze, and optimize your portfolio across all asset classes mentioned in your requirements.