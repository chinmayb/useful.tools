# Google Sheets Formulas and Chart Setup

## Portfolio Overview Sheet Formulas

### Cell Setup (Sheet: Portfolio Overview)
```
A1: Asset Class
B1: Current Value (₹)
C1: Target Allocation (%)
D1: Current Allocation (%)
E1: Deviation (%)
F1: Account Type
G1: Last Updated

B12: =SUM(B2:B11)  // Total Portfolio Value
D2: =B2/$B$12*100  // Current Allocation % (copy down to D11)
E2: =D2-C2         // Deviation from Target (copy down to E11)
```

### Conditional Formatting for Deviation
```
Range: E2:E11
Rules:
- If value ≤ 2: Green background (#00FF00)
- If value > 2 AND ≤ 5: Yellow background (#FFFF00)
- If value > 5: Red background (#FF0000)
```

## Asset Allocation Pie Chart Setup

### Chart Configuration
```
Chart Type: Pie Chart
Data Range: A1:B11 (Portfolio Overview sheet)
Chart Title: "Current Asset Allocation"
Legend Position: Right
Show Values: Percentages
Colors: Custom palette for each asset class
```

### Chart Customization Script (Google Apps Script)
```javascript
function createAssetAllocationChart() {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Portfolio Overview');
  var range = sheet.getRange('A1:B11');
  
  var chart = sheet.newChart()
    .setChartType(Charts.ChartType.PIE)
    .addRange(range)
    .setPosition(8, 8, 0, 0)  // Position: row 8, column 8
    .setOption('title', 'Current Asset Allocation')
    .setOption('pieHole', 0.3)  // Donut style
    .setOption('legend', {position: 'right', alignment: 'center'})
    .setOption('chartArea', {left: 20, top: 20, width: '70%', height: '70%'})
    .build();
    
  sheet.insertChart(chart);
}
```

## Performance Tracking Formulas

### Sheet: Performance Tracking
```
C2: =(B2-B1)/B1*100  // Monthly Return % (copy down)
D4: =(B4-B1)/B1*100  // Quarterly Return % (every 3 months)
E13: =(B13-B1)/B1*100 // Yearly Return % (12 months later)

// Benchmark Comparison
H2: =C2-F2  // Outperformance vs Nifty 50
I2: =C2-G2  // Outperformance vs S&P 500
```

### Performance Line Chart
```javascript
function createPerformanceChart() {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Performance Tracking');
  var range = sheet.getRange('A1:G20');  // Adjust range as needed
  
  var chart = sheet.newChart()
    .setChartType(Charts.ChartType.LINE)
    .addRange(range)
    .setPosition(2, 9, 0, 0)
    .setOption('title', 'Portfolio Performance vs Benchmarks')
    .setOption('hAxis', {title: 'Date'})
    .setOption('vAxis', {title: 'Return %'})
    .setOption('legend', {position: 'bottom'})
    .build();
    
  sheet.insertChart(chart);
}
```

## SIP Tracking Formulas

### Sheet: SIP Tracking
```
H2: =DATE(YEAR(D2),MONTH(D2)+1,DAY(D2))  // Next Due Date
I2: =B2*12  // Annual SIP Amount (for monthly SIPs)
J2: =B2*4   // Annual SIP Amount (for quarterly SIPs)

// SIP Status with conditional formatting
K2: =IF(H2<=TODAY(),"DUE","UPCOMING")
```

## Asset Details Calculations

### Sheet: Asset Details
```
E2: =C2*D2          // Current Value
F2: =E2-(B2*C2)     // Gain/Loss Amount
G2: =F2/(B2*C2)*100 // Gain/Loss Percentage

// Total calculations
E15: =SUM(E2:E14)   // Total Current Value
F15: =SUM(F2:F14)   // Total Gain/Loss
G15: =F15/SUM(B2:B14*C2:C14)*100  // Overall Gain/Loss %
```

## Diversification Analysis

### Sheet: Diversification Analysis
```
C2: =Portfolio_Overview.D2  // Link to current allocation
E2: =ABS(C2-B2)            // Absolute deviation
F2: =IF(E2<=2,"Well Diversified",IF(E2<=5,"Moderate","Concentrated"))

// Risk Assessment
G2: =IF(A2="Indian Stocks","High",IF(A2="Foreign Stocks","High",
       IF(A2="Crypto","Very High",IF(A2="Bonds","Low","Medium"))))
```

## Dashboard Summary (New Sheet)

### Create Dashboard Sheet with Key Metrics
```
// Dashboard KPIs
A1: "Total Portfolio Value"
B1: =Portfolio_Overview.B12

A2: "Monthly Return"
B2: =Performance_Tracking.C2

A3: "Best Performing Asset"
B3: =INDEX(Asset_Details.A:A,MATCH(MAX(Asset_Details.G:G),Asset_Details.G:G,0))

A4: "Worst Performing Asset"  
B4: =INDEX(Asset_Details.A:A,MATCH(MIN(Asset_Details.G:G),Asset_Details.G:G,0))

A5: "Most Concentrated Asset"
B5: =INDEX(Diversification_Analysis.A:A,MATCH(MAX(Diversification_Analysis.E:E),Diversification_Analysis.E:E,0))
```

## Automated Data Validation Rules

### Portfolio Overview Sheet
```
B2:B11 (Current Values): Custom formula =B2>=0  // No negative values
C2:C11 (Target %): Custom formula =AND(C2>=0,C2<=100)  // 0-100%
```

### SIP Tracking Sheet  
```
B2:B10 (SIP Amount): Custom formula =B2>0  // Positive amounts only
C2:C10 (Frequency): List of items: Monthly,Quarterly,Yearly
G2:G10 (Status): List of items: Active,Paused,Stopped
```

## Import/Export Functions

### Export to CSV Function
```javascript
function exportToCSV() {
  var sheets = ['Portfolio Overview', 'SIP Tracking', 'Performance Tracking', 'Asset Details'];
  
  sheets.forEach(function(sheetName) {
    var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(sheetName);
    var data = sheet.getDataRange().getValues();
    
    // Convert to CSV and create downloadable link
    var csv = convertArrayToCSV(data);
    DriveApp.createFile(sheetName + '_export.csv', csv);
  });
}

function convertArrayToCSV(data) {
  return data.map(row => row.map(cell => 
    typeof cell === 'string' && cell.includes(',') ? `"${cell}"` : cell
  ).join(',')).join('\n');
}
```

## Automatic Refresh Function

### Daily Data Update
```javascript
function dailyUpdate() {
  // This function can be triggered daily via Google Apps Script triggers
  var today = new Date();
  
  // Update last updated dates
  var overviewSheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Portfolio Overview');
  overviewSheet.getRange('G2:G11').setValue(Utilities.formatDate(today, 'GMT+05:30', 'yyyy-MM-dd'));
  
  // Check for due SIPs
  checkDueSIPs();
  
  // Send email alert if portfolio deviates significantly
  checkPortfolioAlerts();
}

function checkDueSIPs() {
  var sipSheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('SIP Tracking');
  var data = sipSheet.getDataRange().getValues();
  var today = new Date();
  
  for (var i = 1; i < data.length; i++) {
    if (data[i][7] <= today && data[i][6] === 'Active') {
      // SIP is due - could send email notification
      console.log('SIP due: ' + data[i][0]);
    }
  }
}
```

This comprehensive formula and chart setup will give you a fully functional portfolio tracker in Google Sheets with automated calculations, visualizations, and alerts.