# Setup Guide — TechShop AI Automation

This guide explains how to import and configure the TechShop AI Automation workflows in n8n.

## 1. Prerequisites

Before starting, make sure you have:

- An n8n account or self-hosted n8n instance.
- A Google account.
- Access to Google Sheets.
- A Google Gemini API key for the AI assistant.

## 2. Download the Workflows

The sanitized workflow exports are available in:

```text
workflows-public/
```

Available workflows:

1. `TechShop_Product_Data.json`
2. `TechShop_Order_Management.json`
3. `IA_Assist.json`
4. `TechShop_Order_Modify.json`

## 3. Prepare Google Sheets

Create a Google Spreadsheet named:

`TechShop_Product_Catalogue`

Create the following sheets:

- `Stock`
- `Orders`

Configure the columns according to the fields used by the workflows.

### Stock

The product catalogue should contain fields such as:

- id
- sku
- product
- description
- category
- price
- currency
- stock_quantity

Use the exact column names and data types expected by the workflow. Make sure the `sku` field is unique for each product.

### Orders

The order sheet should contain the fields required by the order management workflows, including:

- order_id
- request_id
- customer_name
- phone
- sku
- quantity
- total_price
- status

Use the exact column names expected by the imported workflows.

## 4. Configure Google Sheets Credentials

In n8n:

1. Open Credentials.
2. Create a Google Sheets OAuth2 credential.
3. Connect your Google account.
4. Select this credential in the Google Sheets nodes.

## 5. Configure Google Gemini

For the `IA_Assist` workflow:

1. Create or select a Google Gemini API credential.
2. Assign it to the AI model node.
3. Verify the model configuration.

Never publish API keys or credentials in this repository.

## 6. Import the Workflows

Import each JSON file into n8n.

Recommended configuration order:

1. TechShop_Product_Data
2. TechShop_Order_Management
3. TechShop_Order_Modify
4. IA_Assist

Import only the sanitized JSON files from `workflows-public/`. Do not use the original private exports.

## 7. Reconfigure Workflow References

After importing:

- Reconnect the Google Sheets credentials.
- Select your own Google Spreadsheet and corresponding sheets.
- Update the workflow reference used by the `get_product_catalog` tool in `IA_Assist` to point to your imported `TechShop_Product_Data` workflow.
- Verify webhook paths and URLs.
- Configure any required node references.

## 8. Validation

Before activating the workflows:

- Verify Google Sheets connectivity.
- Verify product catalogue retrieval.
- Verify AI customer support responses.
- Verify order creation and validation.
- Verify order modification rules.

Run tests in a controlled environment before production use.

## 9. Important Security Notes

- Never commit API keys, OAuth tokens, passwords, or private webhook URLs.
- Use your own Google Sheets resources.
- Keep original n8n exports private if they contain internal configuration.
- Review all imported workflow nodes before activation.
