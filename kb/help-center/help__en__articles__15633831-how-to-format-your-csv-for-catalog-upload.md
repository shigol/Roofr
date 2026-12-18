# How to format your CSV for catalog upload | Roofr Help Center

Source: https://help.roofr.com/en/articles/15633831-how-to-format-your-csv-for-catalog-upload
Fetched: 2026-12-18

### **CSV File Requirements for Material Catalog Upload:**

- **Name** is the only required field - all other columns are optional but must still be included in your file.
- Your CSV file must maintain the exact same column order as the template- do not rearrange, add, or remove any columns, even if they're empty.
- Only .csv file format is accepted for upload.


### **Column Descriptions:**

**UUID**

UUID is a unique identifying number that Roofr assigns to each item in your catalog.

**For first-time uploads:**

- Leave the UUID column empty - Roofr will automatically generate these numbers for your new items

**For re-uploading existing items:**

- Keep any existing UUID values as they are - do not change or delete them
- These numbers tell Roofr which items to update rather than create duplicates

**Adding new items during a re-upload:**

- Leave the UUID cell empty for any new items you want to add
- Fill in all other required columns (like Name) for these new items
- Roofr will automatically generate UUIDs for the new items while updating the existing ones

**NAME**

The Name field will be shown on proposals, invoices, and material orders.

- This field is **mandatory** - every item must have a name

**Examples:**

- "Architectural Shingles - Charcoal Gray"
- "Copper Gutters - 6 inch"

💡 **Tip:** Use consistent naming conventions to keep your catalog organized and professional-looking on customer documents.

**DESCRIPTION**

Use this field to provide additional details about your materials. 2000 character limit, including spaces.

**MEASUREMENT**

This field tells Roofr how to calculate material quantities automatically based on your roof measurement reports.

**How it works:**

- Choose measurement types that match how your material is sold/installed
- Roofr will use these measurements to calculate the right quantities in proposals

**Formatting Rules:**

- Separate multiple values with commas: VALUE1, VALUE2
- Only use values from the same category (don't mix Linear Feet with Square Feet)

Available Categories:

| **Measurement** | **Possible Values** | 
| **Linear Feet** | EAVES\_LENTH, VALLEYS\_LENGTH, WALL\_FLASHING\_LENGTH, STEP\_FLASHING\_LENGTH, RIDGES\_LENGTH, RAKES\_LENGTH, HIPS\_LENGTH, TRANSITIONS\_LENGTH, PARAPET\_LENGTH | 
| **Square Feet** | TOTAL\_PITCH\_AREA, TOTAL\_FLAT\_AREA | 
| **Squares** | TOTAL\_PITCH\_AREA\_SQUARES, TOTAL\_FLAT\_AREA\_SQUARES | 

**COVERAGE**

Enter how much area or length one unit of this material covers (e.g., square feet per bundle, linear feet per roll).

**Requirements:**

- Numbers only, must be greater than 0

**Examples:**

- Shingle bundle covers 33.3 sq ft → Enter: 33.3
- Gutter section is 10 linear feet → Enter: 10

**CUSTOM\_UNIT**

Enter one of the following unit types:

Each, Bundle, Foot, Roll, Square, Linear Foot, Square Foot, Piece, Box, Hour, Tube, Sheet, Unit, Can, Bucket, Pail, Carton, Gallon, Day, Panel, Tub, Drum, Bag


If Roofr couldn't match a unit, you'll receive a warning asking you to select an existing unit type.

**COST**

Enter the cost for one unit of this material. Leave this column empty if you intend to integrate supplier pricing. Learn more HERE.

**Requirements:**

- Numbers only (no dollar signs)
- Must be greater than 0

**Examples:**

- If a bundle costs $85.50 → Enter: 85.50
- If a roll costs $120 → Enter: 120

**TAX\_RATE**

Enter the tax rate that you charge to your customer on top of the unit cost of the item.

**WASTE**

Enter the percentage of extra material needed to account for waste and cuts.

**Requirements:**

- Numbers only (no % symbol)

**Examples:**

- For 10% waste → Enter: 10

**ITEM\_TYPE**

Enter material, labor, or other.

**ABC\_SKU**

Enter the material item number from ABC supply.

**BEACON\_SKU**

Enter the material item number from QXO.

**SRS\_SKU**

Enter the material item number from SRS Distribution.

**PURCHASE\_TAX**

Enter the percentage tax amount that you pay to the supplier on that item.
