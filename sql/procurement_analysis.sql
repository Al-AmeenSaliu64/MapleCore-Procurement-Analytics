-- Read-only analytical queries (MySQL 8+). Requires populated procurement_orders table.
USE maplecore_procurement;
   SELECT
    SUM(Original_PO_Value) AS Total_Original_PO_Value,
    SUM(Negotiated_PO_Value) AS Total_Negotiated_PO_Value,
    SUM(Negotiated_Savings) AS Total_Negotiated_Savings
FROM procurement_orders;

SELECT 
Supplier,
SUM(Original_PO_Value) AS Total_Original_PO_Value,
SUM(Negotiated_PO_Value) AS Total_Negotiated_PO_Value,
SUM(Negotiated_Savings) AS Total_Negotiated_Savings
FROM procurement_orders
GROUP BY Supplier
ORDER BY Total_Negotiated_Savings desc;

SELECT 
Supplier,
SUM(Original_PO_Value) AS Total_Original_PO_Value,
SUM(Negotiated_Savings) AS Total_Negotiated_Savings,
ROUND(
	(SUM(Negotiated_Savings)/SUM(Original_PO_Value)) *100,
    2) AS Savings_Rate
FROM procurement_orders
GROUP BY Supplier
ORDER BY Savings_Rate DESC;

SELECT
Supplier,
SUM(Original_PO_Value) AS SUPPLIER_PO_VALUE,
ROUND(
	SUM(Original_PO_Value) / SUM(SUM(Original_PO_Value)) OVER() *100,
    2) AS PO_Value_Share
FROM procurement_orders
GROUP BY Supplier
ORDER BY PO_Value_Share DESC;

SELECT
Item_Category,
Supplier,
SUM(Original_PO_Value) AS Supplier_Category_PO_VALUE,
ROUND(
	SUM(Original_PO_Value) / 
    SUM(SUM(Original_PO_Value)) OVER(PARTITION BY Item_Category) *100,
    2) AS Category_PO_Share
    FROM procurement_orders
    GROUP BY Item_Category, Supplier
    ORDER BY Item_Category, Category_PO_Share DESC;

WITH Category_Shares AS(
SELECT
Item_Category,
Supplier,
SUM(Original_PO_Value) AS Supplier_Category_PO_Value,
ROUND(
SUM(Original_PO_Value) / SUM(SUM(Original_PO_Value)) OVER(PARTITION BY Item_Category) *100,
    2) AS Category_PO_Share
    FROM procurement_orders
    GROUP BY Item_Category, Supplier
    ),
    Ranked_Suppliers AS(
          SELECT
          *,
          ROW_NUMBER() OVER(PARTITION BY Item_Category
							ORDER BY Category_PO_Share DESC
                            ) AS Supplier_Rank
						FROM Category_Shares
                        )
		SELECT
        Item_Category,
        Supplier,
        Supplier_Category_PO_Value,
        Category_PO_Share
        FROM Ranked_Suppliers
        WHERE Supplier_Rank = 1
        ORDER BY Category_PO_Share;
        
        SELECT
        Supplier,
        COUNT(Delivery_Days) AS Deliveries_With_Data,
        ROUND(AVG(Delivery_Days),2) AS Avg_Delivery_Days
        FROM procurement_orders
        WHERE Delivery_Days IS NOT NULL
        GROUP BY Supplier
        ORDER BY Avg_Delivery_Days asc;
        
        SELECT
        Supplier,
        COUNT(*) AS Orders_With_Defect_Data,
        SUM(Quantity) AS Units_With_Quality_Data,
        SUM(Defective_Units) AS Total_Defective_Units,
        ROUND(SUM(Defective_Units) / SUM(Quantity) * 100,
        2) AS Defect_Rate
        FROM procurement_orders
        WHERE Defective_Units IS NOT NULL
        GROUP BY Supplier
        ORDER BY Defect_Rate ASC;
        
        SELECT
        Supplier,
        COUNT(*) AS Total_Orders,
        SUM(CASE WHEN Compliance='Yes' THEN 1 ELSE 0 END) AS Compliant_Orders,
        ROUND(SUM(CASE WHEN Compliance='Yes' THEN 1 ELSE 0 END) / COUNT(*) *100,
        2) As Compliance_Rate
        FROM procurement_orders
        GROUP BY Supplier
		ORDER BY Compliance_Rate DESC;
        
        SELECT
    Supplier,

    ROUND(
        SUM(Negotiated_Savings) / SUM(Original_PO_Value) * 100,
        2
    ) AS Savings_Rate,

    ROUND(
        AVG(Delivery_Days),
        2
    ) AS Avg_Delivery_Days,

    ROUND(
        SUM(Defective_Units) /
        SUM(
            CASE
                WHEN Defective_Units IS NOT NULL THEN Quantity
                ELSE 0
            END
        ) * 100,
        2
    ) AS Defect_Rate,

    ROUND(
        SUM(
            CASE
                WHEN Compliance = 'Yes' THEN 1
                ELSE 0
            END
        ) / COUNT(*) * 100,
        2
    ) AS Compliance_Rate

FROM procurement_orders

GROUP BY Supplier

ORDER BY Supplier;
    
/* ============================================================
   MAPLECORE PROCUREMENT TREND & CATEGORY ANALYSIS

   PURPOSE:
   This single query combines:
   1. Monthly procurement trends
   2. Procurement value by category
   3. Negotiated savings by category
   4. Category share of total PO value
   5. Category savings rate
   6. Company-wide savings rate
   7. Savings opportunity gap

   A negative Savings_Rate_Gap means the category's historical
   negotiated savings rate is below MapleCore's overall rate
   and may deserve closer commercial review.
   ============================================================ */

WITH Monthly_Category AS (

    /* Monthly performance for every procurement category */

    SELECT
        DATE_FORMAT(Order_Date, '%Y-%m') AS Order_Month,
        Item_Category,

        COUNT(*) AS Total_Orders,

        SUM(Original_PO_Value) AS Monthly_PO_Value,

        SUM(Negotiated_PO_Value) AS Monthly_Negotiated_PO_Value,

        SUM(Negotiated_Savings) AS Monthly_Negotiated_Savings

    FROM procurement_orders

    GROUP BY
        DATE_FORMAT(Order_Date, '%Y-%m'),
        Item_Category
),


Category_Totals AS (

    /* Overall performance of each category across the full dataset */

    SELECT
        Item_Category,

        SUM(Original_PO_Value) AS Category_PO_Value,

        SUM(Negotiated_PO_Value) AS Category_Negotiated_PO_Value,

        SUM(Negotiated_Savings) AS Category_Negotiated_Savings

    FROM procurement_orders

    GROUP BY Item_Category
),


Company_Totals AS (

    /* Overall MapleCore procurement values */

    SELECT
        SUM(Original_PO_Value) AS Company_PO_Value,

        SUM(Negotiated_Savings) AS Company_Negotiated_Savings

    FROM procurement_orders
)


SELECT
    MC.Order_Month,

    MC.Item_Category,

    MC.Total_Orders,

    /* Monthly procurement value */
    ROUND(
        MC.Monthly_PO_Value,
        2
    ) AS Monthly_PO_Value,

    /* Monthly value after negotiation */
    ROUND(
        MC.Monthly_Negotiated_PO_Value,
        2
    ) AS Monthly_Negotiated_PO_Value,

    /* Monthly negotiated savings */
    ROUND(
        MC.Monthly_Negotiated_Savings,
        2
    ) AS Monthly_Negotiated_Savings,

    /* Monthly savings percentage */
    ROUND(
        MC.Monthly_Negotiated_Savings
        / MC.Monthly_PO_Value * 100,
        2
    ) AS Monthly_Savings_Rate,


    /* Total value of the category across the dataset */
    ROUND(
        CT.Category_PO_Value,
        2
    ) AS Category_Total_PO_Value,

    /* Total negotiated savings for the category */
    ROUND(
        CT.Category_Negotiated_Savings,
        2
    ) AS Category_Total_Savings,

    /* Category-wide negotiated savings percentage */
    ROUND(
        CT.Category_Negotiated_Savings
        / CT.Category_PO_Value * 100,
        2
    ) AS Category_Savings_Rate,


    /* Percentage of MapleCore's total PO value belonging
       to this category */
    ROUND(
        CT.Category_PO_Value
        / CO.Company_PO_Value * 100,
        2
    ) AS Category_PO_Value_Share,


    /* MapleCore's overall savings percentage */
    ROUND(
        CO.Company_Negotiated_Savings
        / CO.Company_PO_Value * 100,
        2
    ) AS Company_Savings_Rate,


    /* Difference between category savings performance
       and MapleCore's company-wide savings rate */

    ROUND(
        (
            CT.Category_Negotiated_Savings
            / CT.Category_PO_Value * 100
        )
        -
        (
            CO.Company_Negotiated_Savings
            / CO.Company_PO_Value * 100
        ),
        2
    ) AS Savings_Rate_Gap


FROM Monthly_Category MC

JOIN Category_Totals CT
    ON MC.Item_Category = CT.Item_Category

CROSS JOIN Company_Totals CO

ORDER BY
    MC.Order_Month,
    CT.Category_PO_Value DESC;

    




