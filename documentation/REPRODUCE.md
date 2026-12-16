# Reproduction and validation

## Python
Install `python/requirements.txt`, then open `python/maplecore_analysis.ipynb` from the repository root or `python/`. It reads the raw data and writes a regenerated cleaned copy under `python/generated/`. Run `python python/regenerate_supplier_assessment.py` to reproduce the historical assessment from the original rounded supplier KPIs. Validated data in `data/` are unchanged.

## MySQL
Use a disposable MySQL 8+ database called `maplecore_procurement`. Import the cleaned CSV into a staging table named `procurement_orders_staging` (all 16 columns as text, same headers). Use the schema and conversion statements in `sql/original_working_analysis.sql` to populate `procurement_orders`; review its destructive DROP/TRUNCATE statements before execution. Run `sql/procurement_analysis.sql` for the read-only analytical section. The final month/category query repeats full-period category totals; do not sum those repeated totals.

## Power BI
Open `powerbi/MapleCore Power BI.pbip` in Power BI Desktop with PBIP/TMDL support. Keep the paired Report and SemanticModel folders alongside the entry point. In Power Query Manage Parameters, set `DataFolder` to the absolute path of this repository's `data/` directory, then refresh. The preserved report contains three main pages and three hidden detail pages. The working model's local data path has been replaced with a placeholder. Desktop reopening and refresh were not tested during repository preparation.

## Web companion
From the repository root run `python web/build.py`, then `node web/tests/model.test.cjs` (Node.js available separately). Open `web/dist/index.html` directly; all data and assets are embedded. For a static deployment, publish the generated index.html. This is the separate web recreation, not a live embedded Power BI report. The existing production website remains unchanged.

## Scope and limitations
The public notebook is a portable reproduction copy, not a byte-for-byte archive. Saved notebook outputs and local paths were removed; the early redundant delivery-date assignment and a display-only indentation error were corrected. The validated input tables and Power BI visual definitions are unchanged. Historical supplier assessments use rounded full-period SQL KPIs, while dynamic transaction metrics respond to filters. See validation.json and DATA-LICENSE.md.

## Repository packaging checks
- Portable notebook code cells executed sequentially: passed (777 orders; financial totals reconciled).
- Historical supplier assessment script: passed; all columns matched validated source.
- Web production build and Node analytical tests: passed.
- Three main pages rendered from the rebuilt HTML in Chromium with no page errors; screenshots are included. This is not a full browser interaction regression test.
- The consolidated repo-root `vercel.json` builds `web/dist`; the original live deployment was not changed.
- SQL execution and Power BI Desktop refresh were not repeated in this environment.
