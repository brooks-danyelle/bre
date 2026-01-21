# Objective
Using mock data of 100 securities and 100,000 deals, each respective deal with 3 revalution dates, generate a single output file with rules and data enrichments applied.  
&nbsp; 
&nbsp; 
# Business Outcomes
1. **Enhanced Efficiency** through self-service rules creation and pipeline building.
1. **Flexbility** and **Adaptability** for adding rules through expressions or reusable rule sets.
1. **Data Lineage** to understand downstream/upstream effects of rules. 
&nbsp; 
&nbsp; 
# Demo Outline
For this demo, we are leveraging the medallion architecture to divide the data workflow into three layers: Bronze, Silver, and Gold. 

&nbsp; 
### Bronze Layer 
Extract and Enrich
1. **Load** data from base tables and add columns from joining to other datasets.
1. **Apply rules** to:
    1. Enrich data with **lookups** from "Portfolio_to_GL" table.
    1. Populate missing column by **parsing data** from existing columns (ie. ```maturity_date``` and ```coupon_rate```)
    1. Fill in missing `location`, `gl_level1`, `gl_level2`, and `gl_level3` columns with default values. 
1. Output as "enriched_trade_file_1" bronze file. 
&nbsp; 
&nbsp; 

### Silver Layer 
Data tagging and currency conversion
1. **Apply rules** to:
    1. Create new column `Exclude_Flag` and tag deals labeled as `LOANS` with `Y`.
    1. Use exchange rate lookup to convert non-AUD revaluation values to AUD.
1. Output as "enriched_trade_file_1" silver file.

&nbsp; 
&nbsp; 
### Gold Layer 
Filtered and business-ready aggregations
1. **Add rules** to:
    1. Filter where `issuer_type` = `GOV` or `SEMI`
    1. Filter where `maturity_date` >= `current_date()`
    1. Filter where `counterparty_name` contains `Ext`
1. **Sum** AUD revaluation value for every deal and **group by** security_name. 
1. **Output** aggregate level (gold) level data to file or table destination.