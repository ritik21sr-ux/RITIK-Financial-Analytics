# Power BI report guide

The `.pbix` file is not included: it has to be built in Power BI Desktop, which is not available where this repo was prepared. The model and measures below are what the report uses.

1. Get Data > Text/CSV: load the three files in `outputs/powerbi/`.
2. Paste `measures.dax` into a new Measures table.
3. Page 1 "Close status": cards for Material Lines, Bank Exceptions, Unidentified Bank Items, Exception Value.
4. Page 2 "Budget vs actual": clustered bar of Budget vs Actual by line (slicer on month), table with Variance and Variance %.
5. Page 3 "Agent trace": table of `agent_trace` (step, tool, why, observation) so a reviewer can see what the agent did and why.
