// Tabular Editor Advanced Scripting: creates/updates measures in _Measures (idempotent).
// Import CSV tables first with exact names, create relationships per build guide, then run and Save.
if (!Model.Tables.Any(t => t.Name == "_Measures")) Model.AddCalculatedTable("_Measures", "ROW(\"x\", 1)");

var m_69416 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Spend");
if (m_69416 == null) m_69416 = Model.Tables["_Measures"].AddMeasure("Spend", "SUM ( FactAdPerformance[spend_egp] )", "01 Base");
else { m_69416.Expression = "SUM ( FactAdPerformance[spend_egp] )"; m_69416.DisplayFolder = "01 Base"; }
m_69416.FormatString = "#,##0";
var m_30472 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Impressions");
if (m_30472 == null) m_30472 = Model.Tables["_Measures"].AddMeasure("Impressions", "SUM ( FactAdPerformance[impressions] )", "01 Base");
else { m_30472.Expression = "SUM ( FactAdPerformance[impressions] )"; m_30472.DisplayFolder = "01 Base"; }
m_30472.FormatString = "#,##0";
var m_78444 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Clicks");
if (m_78444 == null) m_78444 = Model.Tables["_Measures"].AddMeasure("Clicks", "SUM ( FactAdPerformance[clicks] )", "01 Base");
else { m_78444.Expression = "SUM ( FactAdPerformance[clicks] )"; m_78444.DisplayFolder = "01 Base"; }
m_78444.FormatString = "#,##0";
var m_52891 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Sessions");
if (m_52891 == null) m_52891 = Model.Tables["_Measures"].AddMeasure("Sessions", "SUM ( FactSessions[sessions] )", "01 Base");
else { m_52891.Expression = "SUM ( FactSessions[sessions] )"; m_52891.DisplayFolder = "01 Base"; }
m_52891.FormatString = "#,##0";
var m_85413 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Orders");
if (m_85413 == null) m_85413 = Model.Tables["_Measures"].AddMeasure("Orders", "COUNTROWS ( FactOrders )", "01 Base");
else { m_85413.Expression = "COUNTROWS ( FactOrders )"; m_85413.DisplayFolder = "01 Base"; }
m_85413.FormatString = "#,##0";
var m_92659 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Net Revenue");
if (m_92659 == null) m_92659 = Model.Tables["_Measures"].AddMeasure("Net Revenue", "SUM ( FactOrders[net_revenue_egp] )", "01 Base");
else { m_92659.Expression = "SUM ( FactOrders[net_revenue_egp] )"; m_92659.DisplayFolder = "01 Base"; }
m_92659.FormatString = "#,##0";
var m_9871 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Gross Profit");
if (m_9871 == null) m_9871 = Model.Tables["_Measures"].AddMeasure("Gross Profit", "SUM ( FactOrders[gross_profit_egp] )", "01 Base");
else { m_9871.Expression = "SUM ( FactOrders[gross_profit_egp] )"; m_9871.DisplayFolder = "01 Base"; }
m_9871.FormatString = "#,##0";
var m_16379 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "New Customers");
if (m_16379 == null) m_16379 = Model.Tables["_Measures"].AddMeasure("New Customers", "COUNTROWS ( DimCustomer )", "01 Base");
else { m_16379.Expression = "COUNTROWS ( DimCustomer )"; m_16379.DisplayFolder = "01 Base"; }
m_16379.FormatString = "#,##0";
var m_56088 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "ROAS");
if (m_56088 == null) m_56088 = Model.Tables["_Measures"].AddMeasure("ROAS", "DIVIDE ( [Net Revenue], [Spend] )", "02 Efficiency");
else { m_56088.Expression = "DIVIDE ( [Net Revenue], [Spend] )"; m_56088.DisplayFolder = "02 Efficiency"; }
m_56088.FormatString = "0.00";
var m_85928 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "MER");
if (m_85928 == null) m_85928 = Model.Tables["_Measures"].AddMeasure("MER", "DIVIDE ( [Net Revenue], [Spend] )", "02 Efficiency");
else { m_85928.Expression = "DIVIDE ( [Net Revenue], [Spend] )"; m_85928.DisplayFolder = "02 Efficiency"; }
m_85928.FormatString = "0.00";
var m_5498 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "CAC");
if (m_5498 == null) m_5498 = Model.Tables["_Measures"].AddMeasure("CAC", "DIVIDE ( [Spend], [New Customers] )", "02 Efficiency");
else { m_5498.Expression = "DIVIDE ( [Spend], [New Customers] )"; m_5498.DisplayFolder = "02 Efficiency"; }
m_5498.FormatString = "#,##0";
var m_98395 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "CPA");
if (m_98395 == null) m_98395 = Model.Tables["_Measures"].AddMeasure("CPA", "DIVIDE ( [Spend], [Orders] )", "02 Efficiency");
else { m_98395.Expression = "DIVIDE ( [Spend], [Orders] )"; m_98395.DisplayFolder = "02 Efficiency"; }
m_98395.FormatString = "#,##0";
var m_97875 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "CTR");
if (m_97875 == null) m_97875 = Model.Tables["_Measures"].AddMeasure("CTR", "DIVIDE ( [Clicks], [Impressions] )", "02 Efficiency");
else { m_97875.Expression = "DIVIDE ( [Clicks], [Impressions] )"; m_97875.DisplayFolder = "02 Efficiency"; }
m_97875.FormatString = "0.00%";
var m_30111 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "CPC");
if (m_30111 == null) m_30111 = Model.Tables["_Measures"].AddMeasure("CPC", "DIVIDE ( [Spend], [Clicks] )", "02 Efficiency");
else { m_30111.Expression = "DIVIDE ( [Spend], [Clicks] )"; m_30111.DisplayFolder = "02 Efficiency"; }
m_30111.FormatString = "0.00";
var m_97253 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "CPM");
if (m_97253 == null) m_97253 = Model.Tables["_Measures"].AddMeasure("CPM", "DIVIDE ( [Spend], [Impressions] ) * 1000", "02 Efficiency");
else { m_97253.Expression = "DIVIDE ( [Spend], [Impressions] ) * 1000"; m_97253.DisplayFolder = "02 Efficiency"; }
m_97253.FormatString = "0.0";
var m_72186 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Conversion Rate");
if (m_72186 == null) m_72186 = Model.Tables["_Measures"].AddMeasure("Conversion Rate", "DIVIDE ( [Orders], [Sessions] )", "02 Efficiency");
else { m_72186.Expression = "DIVIDE ( [Orders], [Sessions] )"; m_72186.DisplayFolder = "02 Efficiency"; }
m_72186.FormatString = "0.00%";
var m_18231 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "AOV");
if (m_18231 == null) m_18231 = Model.Tables["_Measures"].AddMeasure("AOV", "DIVIDE ( [Net Revenue], [Orders] )", "02 Efficiency");
else { m_18231.Expression = "DIVIDE ( [Net Revenue], [Orders] )"; m_18231.DisplayFolder = "02 Efficiency"; }
m_18231.FormatString = "#,##0";
var m_84775 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Profit after Ads");
if (m_84775 == null) m_84775 = Model.Tables["_Measures"].AddMeasure("Profit after Ads", "[Gross Profit] - [Spend]", "02 Efficiency");
else { m_84775.Expression = "[Gross Profit] - [Spend]"; m_84775.DisplayFolder = "02 Efficiency"; }
m_84775.FormatString = "#,##0";
var m_56672 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Profit per Spend");
if (m_56672 == null) m_56672 = Model.Tables["_Measures"].AddMeasure("Profit per Spend", "DIVIDE ( [Profit after Ads], [Spend] )", "02 Efficiency");
else { m_56672.Expression = "DIVIDE ( [Profit after Ads], [Spend] )"; m_56672.DisplayFolder = "02 Efficiency"; }
m_56672.FormatString = "0.000";
var m_22964 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Gross Margin %");
if (m_22964 == null) m_22964 = Model.Tables["_Measures"].AddMeasure("Gross Margin %", "DIVIDE ( [Gross Profit], [Net Revenue] )", "02 Efficiency");
else { m_22964.Expression = "DIVIDE ( [Gross Profit], [Net Revenue] )"; m_22964.DisplayFolder = "02 Efficiency"; }
m_22964.FormatString = "0.0%";
var m_77421 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "LTV (Gross Profit)");
if (m_77421 == null) m_77421 = Model.Tables["_Measures"].AddMeasure("LTV (Gross Profit)", "DIVIDE ( [Gross Profit], [New Customers] )", "03 Customer");
else { m_77421.Expression = "DIVIDE ( [Gross Profit], [New Customers] )"; m_77421.DisplayFolder = "03 Customer"; }
m_77421.FormatString = "#,##0";
var m_69615 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "LTV:CAC");
if (m_69615 == null) m_69615 = Model.Tables["_Measures"].AddMeasure("LTV:CAC", "DIVIDE ( [LTV (Gross Profit)], [CAC] )", "03 Customer");
else { m_69615.Expression = "DIVIDE ( [LTV (Gross Profit)], [CAC] )"; m_69615.DisplayFolder = "03 Customer"; }
m_69615.FormatString = "0.00";
var m_96123 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "New Customer Revenue");
if (m_96123 == null) m_96123 = Model.Tables["_Measures"].AddMeasure("New Customer Revenue", "CALCULATE ( [Net Revenue], FactOrders[is_new_customer] = TRUE () )", "03 Customer");
else { m_96123.Expression = "CALCULATE ( [Net Revenue], FactOrders[is_new_customer] = TRUE () )"; m_96123.DisplayFolder = "03 Customer"; }
m_96123.FormatString = "#,##0";
var m_14412 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Returning Revenue");
if (m_14412 == null) m_14412 = Model.Tables["_Measures"].AddMeasure("Returning Revenue", "CALCULATE ( [Net Revenue], FactOrders[is_new_customer] = FALSE () )", "03 Customer");
else { m_14412.Expression = "CALCULATE ( [Net Revenue], FactOrders[is_new_customer] = FALSE () )"; m_14412.DisplayFolder = "03 Customer"; }
m_14412.FormatString = "#,##0";
var m_57219 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Returning Revenue %");
if (m_57219 == null) m_57219 = Model.Tables["_Measures"].AddMeasure("Returning Revenue %", "DIVIDE ( [Returning Revenue], [Net Revenue] )", "03 Customer");
else { m_57219.Expression = "DIVIDE ( [Returning Revenue], [Net Revenue] )"; m_57219.DisplayFolder = "03 Customer"; }
m_57219.FormatString = "0.0%";
var m_96995 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Return Rate");
if (m_96995 == null) m_96995 = Model.Tables["_Measures"].AddMeasure("Return Rate", "DIVIDE ( CALCULATE ( [Orders], FactOrders[returned] = TRUE () ), [Orders] )", "03 Customer");
else { m_96995.Expression = "DIVIDE ( CALCULATE ( [Orders], FactOrders[returned] = TRUE () ), [Orders] )"; m_96995.DisplayFolder = "03 Customer"; }
m_96995.FormatString = "0.0%";
var m_49610 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Delivery Rate");
if (m_49610 == null) m_49610 = Model.Tables["_Measures"].AddMeasure("Delivery Rate", "DIVIDE ( CALCULATE ( [Orders], FactOrders[delivered] = TRUE () ), [Orders] )", "03 Customer");
else { m_49610.Expression = "DIVIDE ( CALCULATE ( [Orders], FactOrders[delivered] = TRUE () ), [Orders] )"; m_49610.DisplayFolder = "03 Customer"; }
m_49610.FormatString = "0.0%";
var m_77505 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "COD Share");
if (m_77505 == null) m_77505 = Model.Tables["_Measures"].AddMeasure("COD Share", "DIVIDE ( CALCULATE ( [Orders], FactOrders[payment_method] = \"COD\" ), [Orders] )", "03 Customer");
else { m_77505.Expression = "DIVIDE ( CALCULATE ( [Orders], FactOrders[payment_method] = \"COD\" ), [Orders] )"; m_77505.DisplayFolder = "03 Customer"; }
m_77505.FormatString = "0.0%";
var m_66489 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Spend MoM %");
if (m_66489 == null) m_66489 = Model.Tables["_Measures"].AddMeasure("Spend MoM %", "VAR Prev = CALCULATE ( [Spend], DATEADD ( DimDate[Date], -1, MONTH ) ) RETURN DIVIDE ( [Spend] - Prev, Prev )", "04 Time");
else { m_66489.Expression = "VAR Prev = CALCULATE ( [Spend], DATEADD ( DimDate[Date], -1, MONTH ) ) RETURN DIVIDE ( [Spend] - Prev, Prev )"; m_66489.DisplayFolder = "04 Time"; }
m_66489.FormatString = "0.0%";
var m_57572 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Revenue MoM %");
if (m_57572 == null) m_57572 = Model.Tables["_Measures"].AddMeasure("Revenue MoM %", "VAR Prev = CALCULATE ( [Net Revenue], DATEADD ( DimDate[Date], -1, MONTH ) ) RETURN DIVIDE ( [Net Revenue] - Prev, Prev )", "04 Time");
else { m_57572.Expression = "VAR Prev = CALCULATE ( [Net Revenue], DATEADD ( DimDate[Date], -1, MONTH ) ) RETURN DIVIDE ( [Net Revenue] - Prev, Prev )"; m_57572.DisplayFolder = "04 Time"; }
m_57572.FormatString = "0.0%";
var m_69237 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "ROAS MoM Change");
if (m_69237 == null) m_69237 = Model.Tables["_Measures"].AddMeasure("ROAS MoM Change", "VAR Prev = CALCULATE ( [ROAS], DATEADD ( DimDate[Date], -1, MONTH ) ) RETURN [ROAS] - Prev", "04 Time");
else { m_69237.Expression = "VAR Prev = CALCULATE ( [ROAS], DATEADD ( DimDate[Date], -1, MONTH ) ) RETURN [ROAS] - Prev"; m_69237.DisplayFolder = "04 Time"; }
m_69237.FormatString = "0.00";
var m_17582 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Spend YoY %");
if (m_17582 == null) m_17582 = Model.Tables["_Measures"].AddMeasure("Spend YoY %", "VAR Prev = CALCULATE ( [Spend], DATEADD ( DimDate[Date], -12, MONTH ) ) RETURN DIVIDE ( [Spend] - Prev, Prev )", "04 Time");
else { m_17582.Expression = "VAR Prev = CALCULATE ( [Spend], DATEADD ( DimDate[Date], -12, MONTH ) ) RETURN DIVIDE ( [Spend] - Prev, Prev )"; m_17582.DisplayFolder = "04 Time"; }
m_17582.FormatString = "0.0%";
var m_38872 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Revenue YoY %");
if (m_38872 == null) m_38872 = Model.Tables["_Measures"].AddMeasure("Revenue YoY %", "VAR Prev = CALCULATE ( [Net Revenue], DATEADD ( DimDate[Date], -12, MONTH ) ) RETURN DIVIDE ( [Net Revenue] - Prev, Prev )", "04 Time");
else { m_38872.Expression = "VAR Prev = CALCULATE ( [Net Revenue], DATEADD ( DimDate[Date], -12, MONTH ) ) RETURN DIVIDE ( [Net Revenue] - Prev, Prev )"; m_38872.DisplayFolder = "04 Time"; }
m_38872.FormatString = "0.0%";
var m_23639 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "CAC YoY %");
if (m_23639 == null) m_23639 = Model.Tables["_Measures"].AddMeasure("CAC YoY %", "VAR Prev = CALCULATE ( [CAC], DATEADD ( DimDate[Date], -12, MONTH ) ) RETURN DIVIDE ( [CAC] - Prev, Prev )", "04 Time");
else { m_23639.Expression = "VAR Prev = CALCULATE ( [CAC], DATEADD ( DimDate[Date], -12, MONTH ) ) RETURN DIVIDE ( [CAC] - Prev, Prev )"; m_23639.DisplayFolder = "04 Time"; }
m_23639.FormatString = "0.0%";
var m_71057 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "Profit Alert Color");
if (m_71057 == null) m_71057 = Model.Tables["_Measures"].AddMeasure("Profit Alert Color", "IF ( [Profit after Ads] < 0, \"#C0392B\", IF ( [LTV:CAC] < 1, \"#E67E22\", \"#1E8449\" ) )", "05 Alerts");
else { m_71057.Expression = "IF ( [Profit after Ads] < 0, \"#C0392B\", IF ( [LTV:CAC] < 1, \"#E67E22\", \"#1E8449\" ) )"; m_71057.DisplayFolder = "05 Alerts"; }
var m_90057 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "ROAS Alert Color");
if (m_90057 == null) m_90057 = Model.Tables["_Measures"].AddMeasure("ROAS Alert Color", "IF ( [ROAS] < 3, \"#C0392B\", IF ( [ROAS] < 3.73, \"#E67E22\", \"#1E8449\" ) )", "05 Alerts");
else { m_90057.Expression = "IF ( [ROAS] < 3, \"#C0392B\", IF ( [ROAS] < 3.73, \"#E67E22\", \"#1E8449\" ) )"; m_90057.DisplayFolder = "05 Alerts"; }
var m_99810 = Model.Tables["_Measures"].Measures.FirstOrDefault(x => x.Name == "CAC Alert Color");
if (m_99810 == null) m_99810 = Model.Tables["_Measures"].AddMeasure("CAC Alert Color", "IF ( [CAC] > 633, \"#C0392B\", IF ( [CAC] > 542, \"#E67E22\", \"#1E8449\" ) )", "05 Alerts");
else { m_99810.Expression = "IF ( [CAC] > 633, \"#C0392B\", IF ( [CAC] > 542, \"#E67E22\", \"#1E8449\" ) )"; m_99810.DisplayFolder = "05 Alerts"; }
